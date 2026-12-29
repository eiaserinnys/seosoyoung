import os
import re
from dataclasses import dataclass, field
from hashlib import sha256
from urllib.parse import quote


def public_id(raw_id: str) -> str:
    return (
        "pub_" + sha256(("seosoyoung-pub:" + raw_id).encode("utf-8")).hexdigest()[:12]
    )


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


UUID = r"[a-fA-F0-9]{8}-(?:[a-fA-F0-9]{4}-){3}[a-fA-F0-9]{12}"


def verify_no_raw_ids(text, raw_ids):
    if any(key.lower() in raw_ids for key in re.findall(UUID, text)):
        raise ValueError("원본 ID 노출")


REFERENCE = re.compile(
    "(?:"
    r"""(?P<arg>(?:(?:root_|parent_|body_)?node_id|card_id)(?:\\?["'])?\s*[:=]\s*(?:\\?["'])?|/api/tree/)|"""
    r"""(?P<call>(?:mcp__atom__)?compile_subtree\(\s*(?:node_id\s*=\s*)?(?:\\?["'])?)|"""
    r"""(?:「[^」\n]+」\s*)?(?:(?:\[[^\]\n]*\])?\(https?://[^/\s]+/#|https?://[^/\s]+/#|(?:node|card):)?"""
    + ")(?P<id>"
    + UUID
    + ")"
)
CALL = re.compile(
    r"""load_skill\(\s*name\s*=\s*['"]([^'"]+)['"][^)]*\)|(?:call|pick|include|catalog):\s*['"]?([\w.-]+)['"]?"""
)
FENCE = re.compile(r"(?ms)^[ \t]*```(?P<lang>[^`\n]*)\n(?P<body>.*?)^[ \t]*```[ \t]*$")
# 코드 블록은 통째로 먼저 잡아 두고, 그 밖에서 백틱 하나로 감싼 링크를 찾는다
WRAPPED_LINK = re.compile(
    r"(?ms)(?P<fence>^[ \t]*```.*?^[ \t]*```[ \t]*$)|"
    r"(?<!`)`(?P<link>\[[^\]\n]+\]\([^)\n]+\))`(?!`)"
)


class Sanitizer:
    def __init__(self, aliases, excluded, internal):
        self.aliases = aliases
        self.excluded = excluded
        self.internal = internal
        self.names = {
            d.slug: d for d in aliases.values() if d.meta["category"] != "rule"
        }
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
        links = set()

        def replace(m):
            key = m["id"].lower()
            if key not in self.internal and not (m["arg"] or m["call"]):
                return m[0]
            target = self.aliases.get(key)
            if not target:
                self.log.append([d.id, key])
                if m["arg"] or m["call"]:
                    return (m["arg"] or m["call"]) + "<PRIVATE_NODE_ID>"
                return "\x00"
            self.edge(d, target)
            if m["arg"]:
                return m["arg"] + target.id
            rel = os.path.relpath(target.path, os.path.dirname(d.path))
            link = f"[{target.meta['title']}]({quote(rel)})"
            links.add(link)
            return link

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
            lambda m: m[1] if m[1].lower() in self.aliases else m[0],
            text,
        )
        text = re.sub(
            r"(?:「[^」\n]+」\s*)?\((?:node|card):(" + UUID + r")\)",
            lambda m: m[1] if m[1].lower() in self.internal else m[0],
            text,
        )
        text = re.sub(
            r"\[([^\]\n]*)\]\(https?://[^/\s]+/#(" + UUID + r")\)",
            lambda m: m[2] if m[2].lower() in self.internal else m[0],
            text,
        )
        text = REFERENCE.sub(replace, text)
        text = re.sub(r"`\x00`", "\x00", text)
        text = re.sub(
            r"(?:「[^」\n]+」\s*)?\(\s*(?:(?:node|card)\s+)?\x00(?:\s*,\s*\x00)*\s*\)",
            "\x00",
            text,
        )
        text = re.sub(r"[ \t]*\x00", "", text)
        text = CALL.sub(call, text)

        def fence(m):
            body = m["body"].strip()
            if not body or (
                m["lang"].strip() == "link"
                and body.startswith("when:")
                and not re.search(r"(?m)^\s*(call|pick|include|catalog):", body)
            ):
                return ""
            return m[0]

        text = FENCE.sub(fence, text)
        # 여기서 만든 링크만 푼다. 원문의 링크 문법 예시는 코드 표시를 유지한다
        return WRAPPED_LINK.sub(lambda m: m["link"] if m["link"] in links else m[0], text)
