import json
from unittest.mock import patch

from conftest import node, uid

from seosoyoung_export.cli import main
from seosoyoung_export.sanitizer import public_id
from seosoyoung_export.screener import scan


def test_filter(tmp_path):
    block = tmp_path / "block.yaml"
    block.write_text("custom: [fixture]")
    secret = "ghp_" + "a" * 36
    hits = scan(
        secret + " a@demo.test 010-1234-5678 192.0.2.5 /Users/sample/ fixture", block
    )
    assert len(hits) >= 6 and secret not in str(hits)
    assert not scan("Python 3.11 API a@example.com 127.0.0.1 0.0.0.0")


@patch("urllib.request.urlopen")
def test_gate(http, run, tmp_path, monkeypatch):
    monkeypatch.setenv("TYPESAFE_API_KEY", "fixture")
    calls = []

    def answer():
        data = json.loads(http.call_args.args[0].data)
        assert set(data["state"]) == {"title", "category", "path", "content"}
        calls.append(len(data["state"]["content"]))
        q = data["questions"]
        assert len(q["score"]["criteria"]) == 10
        assert sum(v["type"] == "noul" for v in q.values()) == 3
        return json.dumps(
            dict(
                answers={
                    k: dict(score=4.5 if len(calls) == 2 else 0, noul=0.1) for k in q
                }
            )
        ).encode()

    http.return_value.__enter__.return_value.read.side_effect = answer
    root = str(tmp_path)
    report = tmp_path / "reports/screening-report.json"
    screen = ["screen", "--export-dir", root, "--report-dir", str(report.parent)]
    verify = ["verify", "--export-dir", root, "--screening-report", str(report)]
    run(node(2, "a", "글" * 21000))
    assert main(screen) == 0
    assert len(calls) == 2 and calls[0] == 20000
    assert json.loads(report.read_text())["flagged_items"][0]["score_10"] == 5
    assert main(verify) != 0
    approvals = tmp_path / "ok.yaml"
    approvals.write_text(f"approved_node_ids: ['{public_id(uid(2))}']")
    assert main([*verify, "--approvals", str(approvals)]) == 0
    run(node(2, "a", "글" * 21000), node(3, "b", "sk-" + "x" * 30), previous=True)
    assert main([*screen, "--incremental"]) == 0
    assert len(calls) == 3
    assert main([*verify, "--approvals", str(approvals)]) != 0


@patch("urllib.request.urlopen")
def test_empty_and_ranked_report(http, run, tmp_path, monkeypatch):
    from hashlib import sha256

    monkeypatch.setenv("TYPESAFE_API_KEY", "fixture")
    m = run(node(2, "empty"), node(3, "high", "a@demo.test"))
    item = m["items"][public_id(uid(2))]
    (tmp_path / item["path"]).write_bytes(b"")
    item["sha256"] = sha256(b"").hexdigest()
    (tmp_path / "data/manifest.json").write_text(json.dumps(m, ensure_ascii=False))

    def answer():
        payload = json.loads(http.call_args.args[0].data)
        score = 9 if payload["state"]["content"] else 5
        return json.dumps(
            {"answers": {k: dict(score=score, noul=0.25) for k in payload["questions"]}}
        ).encode()

    http.return_value.__enter__.return_value.read.side_effect = answer
    assert (
        main(
            [
                "screen",
                "--export-dir",
                str(tmp_path),
                "--report-dir",
                str(tmp_path / "reports"),
                "--workers",
                "1",
            ]
        )
        == 0
    )
    report = (tmp_path / "reports/screening-report.md").read_text().split("## 전체")[0]
    assert report.index("high.md") < report.index("empty.md")
    assert report.count("0.25") == 6 and "email" in report
