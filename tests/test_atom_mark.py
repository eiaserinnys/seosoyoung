import json
from unittest.mock import patch

from conftest import node, uid

from seosoyoung_export.cli import main


@patch("urllib.request.urlopen")
def test_mark(http, monkeypatch):
    monkeypatch.setenv("ATOM_API_KEY", "fixture")
    http.return_value.__enter__.return_value.read.return_value = json.dumps(
        [node(1, "a", tags=["old"]), node(2, "b", tags=["no-export"])]
    ).encode()
    args = ["mark", "--atom-url", "https://example.org", "--node-ids", uid(1), uid(2)]
    assert main([*args, "--dry-run"]) == 0
    assert http.call_count == 1
    assert main(args) == 0
    assert http.call_count == 3
    req = http.call_args.args[0]
    assert req.method == "PATCH"
    assert json.loads(req.data) == dict(tags=["old", "no-export"], expected_version=1)
