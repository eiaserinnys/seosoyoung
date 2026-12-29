import json

from conftest import node, uid

from seosoyoung_export.sanitizer import public_id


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


def test_only_private_references_removed(run, tmp_path):
    plain = "SKILL.md dialogue 2026 개요"
    run(
        node(
            2,
            "공개",
            f"""{plain}
「개요」(node:{uid(4)}) [내부](https://example.org/#{uid(5)})
load_skill(name="dialogue") call: dialogue pick: dialogue include: dialogue catalog: dialogue""",
        ),
        node(
            3,
            "dialogue",
            tags=["no-export"],
            children=[node(4, "개요"), node(5, "2026"), node(6, "SKILL.md")],
        ),
    )
    assert (tmp_path / "docs/skills/공개.md").read_text().split("---\n")[
        -1
    ].strip() == plain


def test_overview_and_duplicates(run, tmp_path):
    overview = "## 시작\n\n* 예시: [문서](sample)"
    folder = node(
        2, "묶음", overview, children=[node(3, "같은 글"), node(4, "같은-글")]
    )
    folder["card_type"] = "structure"
    run(folder)
    base = tmp_path / "docs/skills/묶음"
    assert overview in (base / "index.md").read_text()
    assert (base / "같은-글.md").exists()
    assert (base / f"같은-글-{public_id(uid(4))}.md").exists()
