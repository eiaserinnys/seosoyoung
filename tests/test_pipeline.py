import json
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml
from conftest import node, uid

from seosoyoung_export.cli import main
from seosoyoung_export.screener import scan


def pid(i):
    return "pub_" + sha256(("seosoyoung-pub:" + uid(i)).encode()).hexdigest()[:12]


def read(path):
    return json.loads(path.read_text())


def group(i, title, body="", *children):
    return dict(node(i, title, body, children=children), card_type="structure")


def test_identity_and_pruning(run, tmp_path):
    m = run(
        group(2, "empty", "body_node_id: ''"),
        group(10, "nested", "", group(11, "empty", "body_node_id: ''")),
        group(
            3, "gone", f"body_node_id: {uid(4)}", node(4, "private", tags=["no-export"])
        ),
        group(5, "index", "notes: omit", node(6, "a"), node(7, "b")),
        group(8, "merged", "uses: [private, a]", node(9, "text", "content")),
    )
    assert set(m["items"]) == {pid(i) for i in (5, 6, 7, 8)}
    assert m["items"][pid(8)]["id"] == pid(8)
    log = read(tmp_path / "reports/sanitization.json")
    assert set(log["exported_raw_ids"]) == set(log["raw_to_public"])
    assert log["raw_to_public"][uid(109)] == pid(8)
    assert uid(4) in log["excluded_ids"]
    public = "".join(
        p.read_text()
        for name in ("docs", "data")
        for p in (tmp_path / name).rglob("*")
        if p.is_file()
    )
    assert not any(
        x in public
        for x in [
            *log["exported_raw_ids"],
            "nodeId",
            "cardId",
            "notes",
            "uses",
            "private",
        ]
    )


def test_links(run, tmp_path):
    key = uid(99)
    body = f'''node_id="{key}" root_node_id="{key}" parent_node_id: {key}
/api/tree/{key}/children compile_subtree("{key}")
text (node `{key}`) (`{key}`, `{key}`) (`{key}`) `{key}`
```python
`{key}`
```
```link
call: hidden
when: example
```
```link
call: open
when: keep
```'''
    run(node(2, "open", body), node(3, "hidden", tags=["no-export"]))
    text = (tmp_path / "docs/skills/open.md").read_text().split("---\n")[-1]
    assert text.count("<PRIVATE_NODE_ID>") == 5
    assert 'compile_subtree("<PRIVATE_NODE_ID>")' in text
    assert "text\n" in text and "keep" in text
    assert not any(s in text for s in ("python", "example", "()", "`` "))


def test_backticked_reference_becomes_link(run, tmp_path):
    key = uid(3)
    body = f"""see `{key}` and ``{key}`` as `[text](url)`
```text
`{key}`
```"""
    run(node(2, "open", body), node(3, "target", "payload"))
    text = (tmp_path / "docs/skills/open.md").read_text().split("---\n")[-1]
    assert "see [target](target.md) and ``[target](target.md)`` as `[text](url)`" in text
    assert "```text\n`[target](target.md)`\n```" in text


def test_escaped_quote_reference(run, tmp_path):
    key = uid(99)
    body = (
        f'compile_subtree(node_id=\\"{key}\\", depth=0) '
        f'compile_subtree(\\"{key}\\") node_id=\\"{key}\\"'
    )
    run(node(2, "open", body))
    text = (tmp_path / "docs/skills/open.md").read_text()
    assert 'compile_subtree(node_id=\\"<PRIVATE_NODE_ID>\\", depth=0)' in text
    assert 'compile_subtree(\\"<PRIVATE_NODE_ID>\\")' in text
    assert 'node_id=\\"<PRIVATE_NODE_ID>\\"' in text


def test_redaction_and_catalog(run, tmp_path):
    cfg = tmp_path / "config.yaml"
    data = yaml.safe_load(cfg.read_text())
    data["roots"][0].update(mode="catalogs", category="catalog")
    cfg.write_text(yaml.safe_dump(data))
    rules = tmp_path / "rules.yaml"
    rules.write_text("""
strip_sections: [{path_glob: 'docs/skills/*', heading_regex: '^Remove'}]
strip_lines: [{path_glob: '*', regex: 'erase'}]
replacements:
  - {path_glob: '*', regex: 'sample', replace: middle, ignore_case: true}
  - {path_glob: '*', regex: middle, replace: final}
drop_tags: ['^omit']
drop_frontmatter_keys: [sample_cues]
""")
    run(
        group(
            2,
            "SAMPLE",
            "description: SAMPLE\naxis: SAMPLE\napplies_to: [SAMPLE]\nsample_cues: [secretcue]\ntags: [omit1, SAMPLE]",
            node(3, "body", "## Remove\na\n### sub\nb\n## Keep\nerase\nSAMPLE"),
        ),
        rules=rules,
    )
    n = read(tmp_path / "data/graph.json")["nodes"][0]
    text = (tmp_path / n["markdownPath"]).read_text()
    assert n["summary"] == n["title"] == "final" and n["tags"] == ["final"]
    assert n["catalogMeta"]["axis"] == "final" and n["catalogMeta"]["appliesTo"] == [
        "final"
    ]
    assert "## Keep\nfinal" in text
    for token in ("SAMPLE", "secretcue", "erase", "Remove", "### sub", "omit1"):
        assert token not in text + str(n)


def test_profiles_and_scenarios(run, tmp_path):
    cfg = tmp_path / "config.yaml"
    data = yaml.safe_load(cfg.read_text())
    data["roots"].append(
        dict(
            node_id=uid(8),
            mode="rules",
            category="rule",
            subcategory="base",
            output_dir="docs/rules",
        )
    )
    data["profiles"] = [
        dict(id="base", label="base", rule_root_ids=[uid(8)]),
        dict(
            id="app",
            label="app",
            inherits_from=["base"],
            pinned_skill_root_ids=[uid(7)],
            extended_skill_root_ids=[uid(3)],
        ),
    ]
    data["presentation_scenarios"] = [
        dict(
            id="demo",
            title="demo",
            profile_id="app",
            steps=[
                dict(id=k, headline=k, caption=k, slugs=s)
                for k, s in [
                    ("boot", []),
                    ("search", ["a"]),
                    ("dynamic_load", ["b", "absent"]),
                ]
            ],
        )
    ]
    cfg.write_text(yaml.safe_dump(data))
    alias = dict(node(7, "alias", is_symlink=True), card_id=uid(102))
    run(
        node(2, "a", "call: b"),
        node(3, "b", "payload"),
        extra=[node(8, "rule", "abc"), alias],
    )
    g = read(tmp_path / "data/graph.json")
    assert g["schemaVersion"] == "1.1"
    p = g["profiles"][1]
    assert (
        p["alwaysRuleIds"] == [pid(8)]
        and p["pinnedSkillIds"] == [pid(2)]
        and p["extendedSkillIds"] == [pid(3)]
    )
    assert (
        p["alwaysChars"] == 3
        and p["initialInjectedChars"] == 4
        and p["frontmatterIndexChars"] == 1
    )
    assert (
        g["nodes"][0]["profiles"] == ["app"]
        and g["nodes"][0]["loadMode"] == "on_demand"
    )
    steps = g["presentationScenarios"][0]["steps"]
    assert steps[0]["activeNodeIds"] == [pid(8)]
    assert set(steps[-1]["activeNodeIds"]) == {pid(8), pid(2), pid(3)}
    assert steps[-1]["activeEdges"] == g["edges"] and steps[-1]["savedRatio"] == 0
    from seosoyoung_export.graph_builder import validate_graph

    for values, bad in [
        (p["alwaysRuleIds"], "missing"),
        (steps[0]["activeNodeIds"], "missing"),
        (steps[0]["activeEdges"], dict(source=pid(3), target=pid(2), type="reference")),
    ]:
        values.append(bad)
        with pytest.raises(ValueError):
            validate_graph(g, tmp_path, set())
        values.pop()


def test_config():
    cfg = yaml.safe_load(Path("config/export.yaml").read_text())
    assert [p["id"] for p in cfg["profiles"]] == [
        "common",
        "claude",
        "coding",
        "seosoyoung",
        "writer",
    ]
    assert {s["id"]: len(s["steps"]) for s in cfg["presentation_scenarios"]} == {
        "digest-post": 4,
        "seosoyoung-shorts": 4,
    }


def test_patterns():
    assert not scan("CHARACTER CONCURRENTLY CIEDE2000 COMPLETED DEPRECATED")
    assert not scan(uid(2) + ".png")
    text = (
        "U12345678 ~/demo/file --vault-path sample UC"
        + "z" * 22
        + " zone "
        + "a" * 32
        + " "
        + uid(2)
    )
    assert {h["category"] for h in scan(text)} == {
        "slack",
        "path",
        "vault_path",
        "youtube_channel_id",
        "hex_id",
        "raw_uuid",
    }


@patch("seosoyoung_export.screener.jev", return_value={"score_10": 1})
def test_low_score_and_verify(mock, run, tmp_path):
    run(
        node(2, "title", "x" * 220 + " marker"), node(3, "excluded", tags=["no-export"])
    )
    block = tmp_path / "block.yaml"
    block.write_text("custom: [marker]")
    reports = tmp_path / "reports"
    common = ["--export-dir", str(tmp_path)]
    assert (
        main(
            ["screen", *common, "--blocklist", str(block), "--report-dir", str(reports)]
        )
        == 0
    )
    report = reports / "screening-report.json"
    assert read(report)["items"][0]["flagged"]
    verify = ["verify", *common, "--screening-report", str(report)]
    assert main(verify) == 1
    ok = tmp_path / "ok.yaml"
    ok.write_text(f"approved_ids: [{pid(2)}]")
    verify.extend(["--approvals", str(ok), "--blocklist", str(block)])
    assert main(verify) == 0
    for path, key in [
        ("docs/INDEX.md", uid(3)),
        ("data/manifest.json", uid(102)),
        ("data/graph.json", uid(2)),
        ("data/graph.json", "marker"),
    ]:
        file = tmp_path / path
        orig = file.read_text()
        file.write_text(
            orig.replace("title", key)
            if path.endswith(".md")
            else orig.replace('"title": "title"', f'"title": "{key}"', 1)
        )
        assert main(verify) == 1
        file.write_text(orig)


def test_scoped_and_extended_membership(run, tmp_path):
    cfg = tmp_path / "config.yaml"
    data = yaml.safe_load(cfg.read_text())
    data["roots"].append(
        dict(
            node_id=uid(8),
            mode="rules",
            category="rule",
            subcategory="base",
            output_dir="docs/rules",
        )
    )
    data["profiles"] = [
        dict(
            id="app",
            label="app",
            scoped_root_ids=[uid(8)],
            extended_skill_root_ids=[uid(3)],
        )
    ]
    cfg.write_text(yaml.safe_dump(data))
    run(node(3, "extra"), extra=[node(8, "rule", "abc")])
    graph = read(tmp_path / "data/graph.json")
    assert {n["title"]: n["profiles"] for n in graph["nodes"]} == {
        "rule": ["app"],
        "extra": ["app"],
    }
