import json
import os
import re
import time
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError

import yaml

from .graph_builder import validate_graph
from .manifest import digest, now, save
from .sanitizer import verify_no_raw_ids

RULES = {
    "secret": r"(?:gh[po]_|github_pat_|sk-(?:ant-)?|xox[baprs]-)[\w-]{10,}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|eyJ[\w-]+\.[\w-]+\.[\w-]+|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i:Bearer)\s+[a-zA-Z0-9._~+/=-]{10,}",
    "email": r"(?<![\w.+-])[\w.+-]+@(?!example\.(?:org|net|com)\b)[\w.-]+\.[a-zA-Z]{2,}",
    "phone": r"(?<!\d)(?:0|\+82[- ]?)1[016789][- ]?\d{3,4}[- ]?\d{4}(?!\d)",
    "ip": r"\b(?!127\.|0\.0\.0\.0\b)(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b",
    "path": r"(?:/(?:home|Users)/[^/\s]+/|/mnt/[a-z]/[^/\s]+/|[A-Za-z]:\\(?:Users|[A-Za-z0-9._-]+-root)\\|~/[\w.-]+/)",
    "slack": r"\b(?!CIEDE2000\b)[UWCTGD](?=[A-Z0-9]*\d)[A-Z0-9]{8,12}\b",
    "vault_path": r"""(?:\bsecret/data/[a-zA-Z0-9_/-]+|\bget_secret\(\s*['"][^'"]+['"]|--vault-path\s+\S+)""",
    "youtube_channel_id": r"\bUC[A-Za-z0-9_-]{22}\b",
    "hex_id": r"(?i:(?:account|zone|domain|cert|project|eas)[^\n]{0,24}\b[0-9a-f]{32,40}\b)",
    "raw_uuid": r"(?<![/\w-])\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b(?![./](?:png|jpg|jpeg|webp|gif|svg))",
}
QUESTIONS = {
    "has_personal_info": "개인 식별 정보가 있는가?",
    "has_company_or_confidential_project": "회사 또는 비공개 프로젝트 정보가 있는가?",
    "has_internal_infra_or_secret": "내부 인프라 또는 비밀 정보가 있는가?",
}
LEVELS = [
    "공개 기술 자료",
    "일반 예시",
    "가상 식별자",
    "모호한 내부 맥락",
    "약한 식별 단서",
    "직접 검토가 필요한 내부 단서",
    "식별 가능한 조직",
    "개인 정보",
    "기밀 프로젝트 또는 인프라",
    "인증 정보 또는 중대 기밀",
]


def scan(text, blocklist=None):
    rules = list(RULES.items())
    if blocklist:
        for category, entries in (yaml.safe_load(blocklist.read_text()) or {}).items():
            for entry in entries:
                rules.append(
                    (
                        category,
                        re.escape(entry) if isinstance(entry, str) else entry["regex"],
                    )
                )
    return [
        dict(category=k, offset=m.start(), value="***" if k == "secret" else m[0])
        for k, pattern in rules
        for m in re.finditer(pattern, text)
    ]


def jev(chunk, item):
    questions = {k: dict(type="noul", instructions=v) for k, v in QUESTIONS.items()}
    questions["score"] = dict(
        type="score", instructions="공개 시 정보 노출 위험을 평가하라", criteria=LEVELS
    )
    payload = dict(
        model="jev-latest",
        state=dict(
            title=item["title"],
            category=item["category"],
            path=item["path"],
            content=chunk,
        ),
        questions=questions,
    )
    req = urllib.request.Request(
        os.environ.get("TYPESAFE_API_URL", "https://api.typesafe.ai/v1/systemone"),
        json.dumps(payload, ensure_ascii=False).encode(),
        {
            "Authorization": "Bearer " + os.environ["TYPESAFE_API_KEY"],
            "Content-Type": "application/json",
        },
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as res:
                answers = json.loads(res.read())["answers"]
            raw = answers["score"]["score"]
            if not 0 <= raw <= 9:
                raise ValueError("점수 범위 오류")
            return dict(
                score_10=round(raw * (10.0 / 9.0), 2),
                **{k: answers[k]["noul"] for k in QUESTIONS},
            )
        except HTTPError as exc:
            if attempt == 3 or (exc.code != 429 and exc.code < 500):
                raise
            time.sleep(2**attempt)


def screen(a):
    root = a.export_dir
    path = a.manifest or root / "data/manifest.json"
    data = json.loads(path.read_text())
    items = data["items"]
    ids = list(items)
    if a.incremental:
        ids = data["changes"]["added"] + data["changes"]["modified"]

    def check(i):
        item = items[i]
        p = root / item["path"]
        if digest(p) != item["sha256"]:
            raise ValueError("문서 변경 후 다시 내보내세요")
        text = p.read_text()
        hits = scan(text, a.blocklist)
        scores = {"score_10": None}
        if not a.skip_jev:
            text = re.sub(RULES["secret"], "***", text)
            chunks = []
            for start in range(0, max(1, len(text)), 19600):
                chunks.append(jev(text[start : start + 20000], item))
                if start + 20000 >= len(text):
                    break
            scores = {k: max(c[k] for c in chunks) for k in chunks[0]}
        fatal = any(h["category"] == "secret" for h in hits)
        flagged = (
            fatal
            or bool(hits)
            or (scores["score_10"] is not None and scores["score_10"] >= a.threshold)
        )
        item.update(
            reviewStatus="flagged" if flagged else "pending",
            lastReviewedAt=None,
            lastScreeningModel=None if a.skip_jev else "jev-latest",
            lastScreeningScore=scores["score_10"],
        )
        return dict(
            nodeId=i,
            path=item["path"],
            sha256=item["sha256"],
            hits=hits,
            fatal=fatal,
            flagged=flagged,
            **scores,
        )

    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(check, ids))
    flagged = [r for r in results if r["flagged"]]
    distribution = Counter(
        str(int(r["score_10"])) if r["score_10"] is not None else "미채점"
        for r in results
    )
    report = a.report_dir
    local = report / "sanitization.json"
    excluded = json.loads(local.read_text())["excluded_ids"] if local.exists() else []
    save(path, data)
    save(
        report / "screening-report.json",
        dict(
            items=results,
            flagged_items=flagged,
            threshold=a.threshold,
            excluded_ids=excluded,
            distribution=distribution,
            total=len(items),
            screened=len(results),
        ),
    )
    lines = [
        "# 공개 검토",
        f"전체 {len(items)}건, 검사 {len(results)}건, 판정 대상 {len(flagged)}건",
        "## 점수 분포",
        "|점수 구간 하한|건수|",
        "|:-|:-|",
    ]
    lines.extend(f"|{k}|{v}|" for k, v in sorted(distribution.items()))
    lines.extend(
        [
            "## 판정 대상",
            "|문서|ID|점수|개인 정보|회사 및 기밀|내부 인프라 및 비밀|정규식 적중|",
            "|:-|:-|:-|:-|:-|:-|:-|",
        ]
    )
    for r in sorted(flagged, key=lambda row: row["score_10"] or 0, reverse=True):
        counts = Counter(h["category"] for h in r["hits"])
        summary = ", ".join(f"{k} {v}건" for k, v in counts.items()) or "없음"
        probabilities = "|".join(str(r.get(k, "미채점")) for k in QUESTIONS)
        lines.append(
            f"|{r['path']}|{r['nodeId']}|{r['score_10']}|{probabilities}|{summary}|"
        )
    lines.extend(["## 전체", "|문서|ID|점수|상태|", "|:-|:-|:-|:-|"])
    for i, m in items.items():
        lines.append(f"|{m['path']}|{i}|{m['lastScreeningScore']}|{m['reviewStatus']}|")
    (report / "screening-report.md").write_text("\n".join(lines) + "\n")


def verify_gate(a):
    root = a.export_dir
    report = json.loads(a.screening_report.read_text())
    approvals = yaml.safe_load(a.approvals.read_text()) if a.approvals else {}
    approved = set(approvals.get("approved_ids", [])) | set(
        approvals.get("approved_node_ids", [])
    )
    local = json.loads(a.screening_report.with_name("sanitization.json").read_text())
    raw_ids = set(local["excluded_ids"]) | set(local["exported_raw_ids"])
    path = root / "data/manifest.json"
    data = json.loads(path.read_text())
    items = data["items"]
    graph = json.loads((root / "data/graph.json").read_text())
    validate_graph(graph, root, raw_ids)
    if a.blocklist:
        for node in graph["nodes"]:
            if scan(
                "\n".join([node["title"], node["summary"], *node["tags"]]), a.blocklist
            ):
                raise ValueError("그래프 검사 적중 " + node["id"])
    if {n["id"]: n["markdownPath"] for n in graph["nodes"]} != {
        i: m["path"] for i, m in items.items()
    }:
        raise ValueError("그래프와 문서 목록 불일치")
    expected = {m["path"] for m in items.values()} | {"docs/INDEX.md"}
    if expected != {
        p.relative_to(root).as_posix() for p in (root / "docs").rglob("*.md")
    }:
        raise ValueError("공개 문서 목록 불일치")
    for p in [path, root / "data/graph.json", *(root / "docs").rglob("*.md")]:
        text = p.read_text()
        verify_no_raw_ids(text, raw_ids)
        if re.search(RULES["secret"], text):
            raise ValueError("비밀 토큰 발견")
    checked = {r["nodeId"]: r for r in report["items"]}
    for i, m in items.items():
        r = checked.get(i)
        if digest(root / m["path"]) != m["sha256"] or (
            r and (r["sha256"] != m["sha256"] or r["fatal"])
        ):
            raise ValueError("검사 결과 불일치")
        score = m["lastScreeningScore"]
        if (
            score is None
            or (r and score != r["score_10"])
            or (not r and i not in data["changes"]["unchanged"])
        ):
            raise ValueError("채점 누락")
        if i not in approved and (
            (r and r["flagged"])
            or m["reviewStatus"] == "flagged"
            or (
                score >= min(5, report["threshold"]) and m["reviewStatus"] != "approved"
            )
        ):
            raise ValueError("미승인 문서 " + i)
        if i in approved:
            m.update(reviewStatus="approved", lastReviewedAt=now())
    save(path, data)
