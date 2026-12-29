import json
from uuid import UUID

import pytest
import yaml


def uid(i):
    return str(UUID(int=i))


def node(i, title, content="", **kw):
    return dict(
        node_id=uid(i),
        card_id=uid(i + 100),
        title=title,
        content=content,
        card_type="knowledge",
        version=1,
        **kw,
    )


@pytest.fixture
def run(tmp_path):
    from seosoyoung_export.cli import main

    config = tmp_path / "config.yaml"
    config.write_text(
        yaml.safe_dump(
            dict(
                repo=dict(owner="sample", name="demo", branch="main"),
                roots=[
                    dict(
                        node_id=uid(1),
                        category="skill",
                        subcategory="common",
                        mode="skills",
                        output_dir="docs/skills",
                    )
                ],
            )
        )
    )

    def export(*nodes, previous=False, rules=None, extra=()):
        snapshot = tmp_path / "input.json"
        snapshot.write_text(
            json.dumps(
                [node(1, "root", children=nodes), node(99, "범위밖"), *extra],
                ensure_ascii=False,
            )
        )
        args = (
            ["--prev-manifest", str(tmp_path / "data/manifest.json")]
            if previous
            else []
        )
        assert (
            main(
                [
                    "export",
                    "--config",
                    str(config),
                    "--snapshot",
                    str(snapshot),
                    "--out",
                    str(tmp_path),
                    "--report-dir",
                    str(tmp_path / "reports"),
                    *(["--redaction-rules", str(rules)] if rules else []),
                    *args,
                ]
            )
            == 0
        )
        return json.loads((tmp_path / "data/manifest.json").read_text())

    return export
