import json
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

import yaml

from . import graph_builder, manifest
from .atom_api import AtomNode, walk
from .sanitizer import ExclusionIndex, Sanitizer, slug, verify_no_excluded_leaks


@dataclass
class Document:
    node: AtomNode
    path: str
    parent: "Document | None"
    meta: dict
    body: str
    refs: list
    depth: int

    @property
    def id(self):
        return self.node.node_id

    @property
    def slug(self):
        return slug(self.node.title)


def export(tree, cfg, out, prev, reports):
    nodes = {n.node_id: n for n in walk(tree)}
    excluded = ExclusionIndex()
    tags = set(cfg.get("exclude_tags", ["no-export"]))
    blocked = {n.card_id for n in nodes.values() if tags.intersection(n.tags)}
    roots = [(nodes[r["node_id"]], r) for r in cfg["roots"]]
    for n in nodes.values():
        if n.card_id in blocked:
            for child in walk([n]):
                excluded.add(child)
    for n in nodes.values():
        if n.card_id in blocked or n.card_id in excluded.ids:
            excluded.add(n)
    docs = []
    aliases = {}
    siblings = set()
    paths = {"docs/INDEX.md"}

    def visit(n, r, folder, parent, trail, root=False):
        if n.node_id in excluded.ids:
            return
        if n.card_id in aliases:
            aliases[n.node_id] = aliases[n.card_id]
            return
        children = [c for c in n.children if c.node_id not in excluded.ids]
        structure = n.card_type == "structure" or root
        grouped = structure and len(trail) == 1 and r["mode"] != "rules"
        name = slug(n.title)
        trail = trail + [n.title]
        body = n.content
        refs = list(n.references)
        meta = {}
        merged = None
        if grouped:
            try:
                parsed = yaml.safe_load(body)
            except yaml.YAMLError:
                parsed = None
            if isinstance(parsed, dict):
                meta = parsed
                body = ""
            if (
                len(children) == 1
                and children[0].card_type == "knowledge"
                and not children[0].children
            ):
                merged = children.pop()
                if merged.card_id in aliases:
                    aliases[n.node_id] = aliases[n.card_id] = aliases[
                        merged.node_id
                    ] = aliases[merged.card_id]
                    return
                body = merged.content
                refs.extend(merged.references)
                structure = False
        if not root:
            if (folder, name) in siblings or (
                not structure and (folder / (name + ".md")).as_posix() in paths
            ):
                name = f"{name}-{n.node_id[:8]}"
            siblings.add((folder, name))
        if not root and structure:
            folder = folder / name
        if not structure or grouped or body.strip():
            path = (folder / ("index.md" if structure else name + ".md")).as_posix()
            if (
                path in paths
                or not path.startswith("docs/")
                or ".." in Path(path).parts
            ):
                raise ValueError(f"출력 경로 확인 필요 {path}")
            paths.add(path)
            meta.update(
                id=n.node_id,
                node_id=n.node_id,
                card_id=n.card_id,
                title=n.title,
                category=r["category"],
                subcategory=r["subcategory"],
                description=meta.get("description", ""),
                tags=list(
                    dict.fromkeys(
                        n.tags
                        + (merged.tags if merged else [])
                        + (meta.get("tags") or [])
                    )
                ),
                updated_at=merged.updated_at if merged else n.updated_at,
                source_path="/".join(trail),
            )
            parent = Document(
                n, path, parent, meta, body, refs, parent.depth + 1 if parent else 0
            )
            docs.append(parent)
            aliases[n.node_id] = aliases[n.card_id] = parent
            if merged:
                aliases[merged.node_id] = aliases[merged.card_id] = parent
        for child in children:
            visit(child, r, folder, parent, trail)

    for root, r in roots:
        visit(root, r, Path(r["output_dir"]), None, [], True)
    for n in nodes.values():
        if n.card_id in aliases:
            aliases[n.node_id] = aliases[n.card_id]
    clean = Sanitizer(
        aliases, excluded, set(nodes) | {n.card_id for n in nodes.values()}
    )
    index = {}
    files = {}
    for d in docs:
        for ref in d.refs:
            key = ref.get("card_id") if isinstance(ref, dict) else ref
            if key in aliases:
                clean.edge(d, aliases[key])
        d.body = clean.clean(d, d.body)

        def sanitize(value):
            if isinstance(value, str):
                return clean.clean(d, value)
            if isinstance(value, list):
                return [sanitize(v) for v in value]
            if isinstance(value, dict):
                return {k: sanitize(v) for k, v in value.items()}
            return value

        for k in d.meta.keys() - {"id", "node_id", "card_id"}:
            d.meta[k] = sanitize(d.meta[k])
        header = yaml.safe_dump(d.meta, allow_unicode=True, sort_keys=False)
        files[d.path] = f"---\n{header}---\n\n{d.body}\n"
        index.setdefault(d.meta["category"], []).append(
            f"- [{d.meta['title']}]({quote(d.path[5:])})"
        )
    files["docs/INDEX.md"] = "# 목차\n" + "".join(
        "\n## " + k + "\n" + "\n".join(v) + "\n" for k, v in index.items()
    )
    for text in files.values():
        verify_no_excluded_leaks(text, excluded.ids)
    old = out / "data/manifest.json"
    if old.exists():
        for item in json.loads(old.read_text())["items"].values():
            p = out / item["path"]
            if item["path"] not in files and p.resolve().is_relative_to(
                (out / "docs").resolve()
            ):
                p.unlink(missing_ok=True)
    for path, text in files.items():
        p = out / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    graph = graph_builder.build(docs, clean.edges, cfg["repo"])
    graph_builder.validate_graph(graph, out, excluded.ids)
    manifest.save(out / "data/graph.json", graph)
    manifest.build(docs, out, prev, reports)
    manifest.save(
        reports / "sanitization.json",
        dict(removed=clean.log, excluded_ids=sorted(excluded.ids)),
    )
