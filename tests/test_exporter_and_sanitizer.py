import json

from conftest import node, uid


def test_public(run, tmp_path):
    hidden = node(4, "숨김", tags=["no-export"], children=[node(5, "비밀")])
    alias = node(6, "별칭", is_symlink=True)
    alias["card_id"] = hidden["card_id"]
    body = f'''compile_subtree(node_id="{uid(3)}") node:{uid(3)}
「비밀」(node:{uid(5)}) 「범위밖」({uid(99)}) card:{uid(104)}
load_skill(name="demo") load_skill(name="숨김")
```link
call: demo
```'''
    run(
        node(2, "한글", body, references=[uid(103), uid(104)]),
        node(3, "demo"),
        hidden,
        alias,
    )
    result = "".join(
        p.read_text()
        for d in ("docs", "data")
        for p in (tmp_path / d).rglob("*")
        if p.is_file()
    )
    assert all(
        s not in result
        for s in ["비밀", "숨김", "범위밖", "별칭", uid(104), uid(5), uid(99)]
    )
    assert (tmp_path / "docs/skills/한글.md").read_text().count("[demo](demo.md)") == 2
    assert "한글" in (tmp_path / "docs/INDEX.md").read_text()
    assert {
        e["type"]
        for e in json.loads((tmp_path / "data/graph.json").read_text())["edges"]
    } == {"reference", "skill_call"}
