import json

import pytest
from conftest import node, uid

from seosoyoung_export.graph_builder import validate_graph
from seosoyoung_export.sanitizer import public_id


def test_changes(run, tmp_path):
    a = node(2, "고정")
    m = run(a, node(3, "변경"), node(4, "삭제"))
    m["items"][public_id(uid(2))].update(reviewStatus="approved", lastScreeningScore=2)
    (tmp_path / "data/manifest.json").write_text(json.dumps(m, ensure_ascii=False))
    m = run(
        a,
        node(3, "변경", "새 글"),
        node(5, "추가"),
        node(4, "삭제", tags=["no-export"]),
        previous=True,
    )
    assert public_id(uid(4)) not in m["items"]
    for i, k in enumerate(["unchanged", "modified", "removed", "added"], 2):
        assert json.loads((tmp_path / "reports/incremental-report.json").read_text())[
            k
        ] == [public_id(uid(i))]
    assert m["items"][public_id(uid(2))]["reviewStatus"] == "approved"
    assert m["items"][public_id(uid(2))]["lastScreeningScore"] == 2


def test_graph(run, tmp_path):
    folder = node(
        2, "묶음", children=[node(3, "a", references=[uid(104)]), node(4, "b")]
    )
    folder["card_type"] = "structure"
    run(folder)
    g = json.loads((tmp_path / "data/graph.json").read_text())
    assert {
        "id",
        "title",
        "category",
        "summary",
        "markdownPath",
        "githubUrl",
        "rawUrl",
    } <= g["nodes"][0].keys()
    assert {e["type"] for e in g["edges"]} == {"hierarchy", "reference"}
    validate_graph(g, tmp_path, set())
    n = g["nodes"].pop()
    with pytest.raises(ValueError):
        validate_graph(g, tmp_path, set())
    g["nodes"].append(n)
    (tmp_path / n["markdownPath"]).unlink()
    with pytest.raises(ValueError):
        validate_graph(g, tmp_path, set())
