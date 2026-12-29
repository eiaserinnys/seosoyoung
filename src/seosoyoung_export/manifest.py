import json
from datetime import datetime, timezone
from hashlib import sha256

from .sanitizer import public_id


def now():
    return datetime.now(timezone.utc).isoformat()


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def build(docs, out, prev, reports):
    prev = {k if k.startswith("pub_") else public_id(k): v for k, v in prev.items()}
    items = {}
    changes = {k: [] for k in ("added", "modified", "unchanged", "removed")}
    for d in docs:
        key = d.id
        h = digest(out / d.path)
        status = (
            "added"
            if key not in prev
            else "unchanged"
            if prev[key]["sha256"] == h and prev[key]["path"] == d.path
            else "modified"
        )
        changes[status].append(key)
        items[key] = dict(
            id=key,
            title=d.meta["title"],
            category=d.meta["category"],
            subcategory=d.meta["subcategory"],
            path=d.path,
            sha256=h,
            atomVersion=d.node.version,
            updatedAt=d.meta["updated_at"],
            reviewStatus="pending",
            lastReviewedAt=None,
            lastScreeningScore=None,
            lastScreeningModel=None,
        )
        if status == "unchanged":
            for field in (
                "reviewStatus",
                "lastReviewedAt",
                "lastScreeningScore",
                "lastScreeningModel",
            ):
                items[key][field] = prev[key].get(field)
    changes["removed"] = sorted(prev.keys() - items.keys())
    save(
        out / "data/manifest.json",
        dict(items=items, changes={k: v for k, v in changes.items() if k != "removed"}),
    )
    save(reports / "incremental-report.json", changes)
    labels = ["추가", "수정", "유지", "삭제"]
    (reports / "incremental-report.md").write_text(
        "\n".join(
            f"## {label} ({len(ids)})\n"
            + "".join(f"- {(items.get(i) or prev[i])['path']} ({i})\n" for i in ids)
            for label, ids in zip(labels, changes.values())
        )
    )
