import json
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

import yaml

from . import graph_builder, manifest
from .atom_api import AtomNode, walk
from .redactor import Redactor
from .sanitizer import ExclusionIndex, Sanitizer, public_id, slug, verify_no_raw_ids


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
    def raw_id(self):
        return self.node.node_id

    @property
    def raw_card_id(self):
        return self.node.card_id

    @property
    def id(self):
        return public_id(self.raw_id)

    @property
    def slug(self):
        return slug(self.meta["title"])


def export(tree, cfg, out, prev, reports, redaction_rules=None):
    redactor = Redactor(redaction_rules)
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
        grouped = structure and not root and r["mode"] in ("skills", "catalogs")
        name = slug(n.title)
        trail = trail + [n.title]
        body = n.content
        refs = list(n.references)
        meta = {}
        merged = None
        body_id = None
        if grouped:
            try:
                parsed = yaml.safe_load(body)
            except yaml.YAMLError:
                parsed = None
            if isinstance(parsed, dict):
                meta = parsed
                body_id = meta.get("body_node_id")
                body = ""
            if (
                len(trail) == 2
                and len(children) == 1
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
        candidate = (
            folder
            / (
                "index.md"
                if root
                else name + "/index.md"
                if structure
                else name + ".md"
            )
        ).as_posix()
        name = slug(redactor.text(candidate, n.title))
        if not root:
            if (folder, name) in siblings or (
                not structure and (folder / (name + ".md")).as_posix() in paths
            ):
                name = f"{name}-{public_id(n.node_id)}"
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
            uses = [v for v in meta.get("uses") or [] if v not in excluded.names]
            selected = {
                k: meta[k]
                for k in ("axis", "applies_to", "sample_cues")
                if k in meta and r["mode"] == "catalogs"
            }
            selected.update(
                title=n.title,
                description=meta.get("description") or "",
                tags=list(
                    dict.fromkeys(
                        n.tags
                        + (merged.tags if merged else [])
                        + (meta.get("tags") or [])
                    )
                ),
                source_path="/".join(trail),
                uses=uses,
            )
            meta = redactor.metadata(candidate, selected)
            meta.update(
                id=public_id(n.node_id),
                category=r["category"],
                subcategory=r["subcategory"],
                updated_at=merged.updated_at if merged else n.updated_at,
            )
            body = redactor.text(candidate, body)
            parent = Document(
                n, path, parent, meta, body, refs, parent.depth + 1 if parent else 0
            )
            docs.append(parent)
            aliases[n.node_id] = aliases[n.card_id] = parent
            if merged:
                aliases[merged.node_id] = aliases[merged.card_id] = parent
        before = len(docs)
        for child in children:
            visit(child, r, folder, parent, trail)
        if (
            grouped
            and len(docs) == before
            and not body.strip()
            and (not body_id or body_id in excluded.ids or body_id not in nodes)
            and not any(c.card_id in aliases for c in children)
        ):
            docs.pop()
            del aliases[n.node_id], aliases[n.card_id]
            paths.remove(path)
            siblings.remove((folder.parent if structure else folder, name))
            if merged:
                del aliases[merged.node_id], aliases[merged.card_id]

    for root, r in roots:
        visit(root, r, Path(r["output_dir"]), None, [], True)
    for n in nodes.values():
        if n.card_id in aliases:
            aliases[n.node_id] = aliases[n.card_id]
    internal = set(nodes) | {n.card_id for n in nodes.values()}
    clean = Sanitizer(aliases, excluded, internal)
    bindings = {}
    for profile in cfg.get("profiles", []):
        bindings[profile["id"]] = {}
        for key, field in graph_builder.BINDINGS.items():
            members = {}
            for root_id in profile.get(key, []):
                if root_id not in nodes:
                    continue
                for child in walk([nodes[root_id]]):
                    target = aliases.get(child.node_id) or aliases.get(child.card_id)
                    if target and child.node_id not in excluded.ids:
                        members[target.id] = None
            bindings[profile["id"]][field] = list(members)
    index = {}
    files = {}
    for d in docs:
        for ref in d.refs:
            key = ref.get("card_id") if isinstance(ref, dict) else ref
            if key in aliases:
                clean.edge(d, aliases[key])
        d.body = clean.clean(d, d.body)

        def sanitize(value, doc=d):
            if isinstance(value, str):
                return clean.clean(doc, value)
            if isinstance(value, list):
                return [sanitize(v) for v in value]
            if isinstance(value, dict):
                return {k: sanitize(v) for k, v in value.items()}
            return value

        for name in d.meta.pop("uses", []):
            if name in clean.names:
                clean.edge(d, clean.names[name], "skill_call")
        for k in d.meta.keys() - {"id"}:
            d.meta[k] = sanitize(d.meta[k])
        public_meta = {k: v for k, v in d.meta.items() if k not in redactor.drop_keys}
        header = yaml.safe_dump(public_meta, allow_unicode=True, sort_keys=False)
        files[d.path] = f"---\n{header}---\n\n{d.body}\n"
        index.setdefault(d.meta["category"], []).append(
            f"- [{d.meta['title']}]({quote(d.path[5:])})"
        )
    files["docs/INDEX.md"] = "# 목차\n" + "".join(
        "\n## " + k + "\n" + "\n".join(v) + "\n" for k, v in index.items()
    )
    for text in files.values():
        verify_no_raw_ids(text, internal)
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
    graph = graph_builder.build(docs, clean.edges, cfg, bindings)
    graph_builder.validate_graph(graph, out, internal)
    manifest.save(out / "data/graph.json", graph)
    manifest.build(docs, out, prev, reports)
    manifest.save(
        reports / "sanitization.json",
        dict(
            removed=clean.log,
            excluded_ids=sorted(excluded.ids),
            exported_raw_ids=sorted(aliases),
            raw_to_public={k: d.id for k, d in aliases.items()},
        ),
    )
