import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml

from .atom_api import AtomClient, load_snapshot, walk
from .exporter import export
from .screener import screen, verify_gate


def mark(a, tree, client):
    ids = set(a.node_ids + a.card_ids)
    if a.from_file:
        ids.update(a.from_file.read_text().split())
    nodes = list(walk(tree))
    if not ids or ids - {k for n in nodes for k in (n.node_id, n.card_id)}:
        raise ValueError("대상 ID 확인 필요")
    seen = set()
    for n in nodes:
        if n.card_id in seen or not ids.intersection((n.node_id, n.card_id)):
            continue
        seen.add(n.card_id)
        if a.tag in n.tags:
            continue
        if not a.dry_run:
            if n.version is None:
                raise ValueError("카드 버전 누락")
            client.update_card_tags(n.card_id, n.tags + [a.tag], n.version)
        print(json.dumps(dict(card_id=n.card_id, dry_run=a.dry_run)))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Atom 공개 문서 내보내기")
    sub = parser.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("mark", help="공개 제외 태그 추가")
    e = sub.add_parser("export", help="문서와 그래프 생성")
    s = sub.add_parser("screen", help="민감 정보 검사")
    v = sub.add_parser("verify", help="공개 조건 검증")
    for p in (m, e):
        p.add_argument("--snapshot", type=Path)
        p.add_argument("--atom-url")
    for p in (e, s):
        p.add_argument("--report-dir", type=Path, default=Path("reports"))
    for p in (s, v):
        p.add_argument("--export-dir", type=Path, required=True)
    for k in ("node", "card"):
        m.add_argument("--" + k + "-ids", nargs="+", default=[])
    m.add_argument("--from-file", type=Path)
    m.add_argument("--tag", default="no-export")
    m.add_argument("--dry-run", action="store_true")
    e.add_argument("--config", type=Path, default=Path("config/export.yaml"))
    e.add_argument("--redaction-rules", type=Path)
    v.add_argument("--blocklist", type=Path)
    e.add_argument("--out", type=Path, required=True)
    e.add_argument("--prev-manifest", type=Path)
    s.add_argument("--manifest", type=Path)
    s.add_argument("--blocklist", type=Path)
    s.add_argument("--threshold", type=float, default=5)
    s.add_argument("--workers", type=int, default=4)
    s.add_argument("--skip-jev", action="store_true")
    group = s.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_true")
    group.add_argument("--incremental", action="store_true")
    v.add_argument("--screening-report", type=Path, required=True)
    v.add_argument("--approvals", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.cmd == "screen":
            screen(a)
        elif a.cmd == "verify":
            verify_gate(a)
        else:
            client = None
            if not a.snapshot or (a.cmd == "mark" and not a.dry_run):
                client = AtomClient(
                    a.atom_url
                    or os.environ.get("ATOM_SERVER_URL")
                    or os.environ["ATOM_API_URL"],
                    os.environ["ATOM_API_KEY"],
                )
            tree = load_snapshot(a.snapshot) if a.snapshot else client.fetch_tree()
            if a.cmd == "mark":
                mark(a, tree, client)
            else:
                prev = (
                    json.loads(a.prev_manifest.read_text())["items"]
                    if a.prev_manifest
                    else {}
                )
                export(
                    tree,
                    yaml.safe_load(a.config.read_text()),
                    a.out,
                    prev,
                    a.report_dir,
                    a.redaction_rules,
                )
    except (re.error, ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
