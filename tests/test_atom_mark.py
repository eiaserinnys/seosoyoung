import json
from unittest.mock import patch

from conftest import node, uid

from seosoyoung_export.cli import main


@patch("urllib.request.urlopen")
def test_mark(http, monkeypatch):
    monkeypatch.setenv("ATOM_API_KEY", "fixture")
    http.return_value.__enter__.return_value.read.return_value = json.dumps(
        [
            node(1, "a", children=[], tags=["old"]),
            node(2, "b", children=[], tags=["no-export"]),
        ]
    ).encode()
    args = ["mark", "--atom-url", "https://example.org", "--node-ids", uid(1), uid(2)]
    assert main([*args, "--dry-run"]) == 0
    assert http.call_count == 1
    assert main(args) == 0
    assert http.call_count == 3
    req = http.call_args.args[0]
    assert req.method == "PATCH"
    assert json.loads(req.data) == dict(tags=["old", "no-export"], expected_version=1)


@patch("urllib.request.urlopen")
def test_live_children(http, monkeypatch):
    monkeypatch.setenv("ATOM_SERVER_URL", "https://example.org")
    monkeypatch.setenv("ATOM_API_URL", "https://example.com")
    monkeypatch.setenv("ATOM_API_KEY", "fixture")
    http.return_value.__enter__.return_value.read.side_effect = [
        json.dumps([row]).encode()
        for row in (node(1, "root"), node(2, "child"), node(3, "leaf", children=[]))
    ]
    assert main(["mark", "--node-ids", uid(3), "--dry-run"]) == 0
    assert [c.args[0].full_url for c in http.call_args_list] == [
        "https://example.org/api/tree",
        *[f"https://example.org/api/tree/{uid(i)}/children" for i in (1, 2)],
    ]
