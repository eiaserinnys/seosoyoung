import os
import re
from dataclasses import dataclass, field
from urllib.parse import quote


def slug(title):
    return (
        re.sub(r"[^\w.-]+", "-", title.strip().removesuffix(".md")).strip("-.")
        or "untitled"
    )


@dataclass
class ExclusionIndex:
    ids: set = field(default_factory=set)
    names: set = field(default_factory=set)

    def add(self, n):
        self.ids.update((n.node_id, n.card_id))
        self.names.update((n.title, slug(n.title)))


def verify_no_excluded_leaks(text, excluded_ids):
    if any(key in text for key in excluded_ids):
        raise ValueError("제외 ID 노출")


UUID = r"[a-fA-F0-9]{8}-(?:[a-fA-F0-9]{4}-){3}[a-fA-F0-9]{12}"
REF = re.compile(
    r"""(?:「[^」\n]+」\s*)?(?P<paren>\()?(?:(?:mcp__atom__)?compile_subtree\(\s*(?:node_id\s*=\s*)?["']?|https?://[^/\s]+/#|node:|card:)?(?P<id>"""
    + UUID
    + r""")"""
)
CALL = re.compile(
    r"""load_skill\(\s*name\s*=\s*['"]([^'"]+)['"][^)]*\)|(?:call|pick|include|catalog):\s*['"]?([\w.-]+)['"]?"""
)


class Sanitizer:
    def __init__(self, aliases, excluded, internal):
        self.aliases = aliases
        self.excluded = excluded
        self.internal = internal
        self.names = {
            d.slug: d for d in aliases.values() if d.meta["category"] != "rule"
        }
        private = (
            excluded.names
            - {n for d in aliases.values() for n in (d.slug, d.node.title)}
            - {""}
        )
        self.private = (
            re.compile("|".join(map(re.escape, sorted(private, key=len, reverse=True))))
            if private
            else None
        )
        self.edges = set()
        self.log = []

    def edge(self, d, target, kind="reference"):
        if d.id != target.id:
            self.edges.add(
                (
                    d.id,
                    target.id,
                    "catalog_use" if target.meta["category"] == "catalog" else kind,
                )
            )

    def clean(self, d, text):
        def replace(m):
            key = m["id"]
            if key not in self.internal:
                return m[0]
            target = self.aliases.get(key)
            if not target or key in self.excluded.ids:
                self.log.append([d.id, key])
                return ""
            self.edge(d, target)
            rel = os.path.relpath(target.path, os.path.dirname(d.path))
            return f"[{target.node.title}]({quote(rel)})"

        def call(m):
            name = m[1] or m[2]
            if name in self.excluded.names:
                self.log.append([d.id, name])
                return ""
            if name in self.names:
                self.edge(d, self.names[name], "skill_call")
            return m[0]

        text = re.sub(
            r"""(?:mcp__atom__)?compile_subtree\(\s*(?:node_id\s*=\s*)?["']?("""
            + UUID
            + r""")[^)]*\)""",
            lambda m: m[1] if m[1] in self.internal else m[0],
            text,
        )
        text = re.sub(REF.pattern + r"(?(paren)\)|)", replace, text)
        text = CALL.sub(call, text)
        if self.private:

            def remove(m):
                self.log.append([d.id, m[0]])
                return ""

            text = self.private.sub(remove, text)
        return text
