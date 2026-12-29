import json
import urllib.request
from dataclasses import dataclass, field


@dataclass
class AtomNode:
    node_id: str
    card_id: str
    parent_node_id: str | None
    position: int
    is_symlink: bool
    card_type: str
    title: str
    content: str
    references: list
    tags: list
    version: int | None
    updated_at: str | None
    children: list = field(default_factory=list)


def normalize(data, fetch_children=None):
    nodes = {}

    def add(row, parent=None):
        c = row.get("card") or row
        key = row.get("node_id") or row["id"]
        nodes[key] = AtomNode(
            key,
            row.get("card_id") or c.get("card_id") or c["id"],
            parent or row.get("parent_node_id"),
            row.get("position") or 0,
            row.get("is_symlink", False),
            c.get("card_type", c.get("type", "knowledge")),
            c["title"],
            c.get("content") or "",
            c.get("references") or [],
            c.get("tags") or [],
            c.get("version"),
            c.get("updated_at"),
        )
        if fetch_children and "children" not in row:
            nodes[key].children = fetch_children(key)
            for child in nodes[key].children:
                child.parent_node_id = key
        for child in row.get("children") or []:
            add(child, key)

    if isinstance(data, dict):
        if "node_id" in data or "id" in data:
            add(data)
        else:
            return normalize(
                next(
                    data[k]
                    for k in ("tree", "nodes", "roots", "children", "data")
                    if k in data
                ),
                fetch_children,
            )
    else:
        for row in data:
            add(row)
    roots = []
    for n in sorted(nodes.values(), key=lambda n: n.position):
        parent = nodes.get(n.parent_node_id)
        (parent.children if parent else roots).append(n)
    return roots


def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.children)


def load_snapshot(path):
    text = path.read_text()
    return normalize(
        [json.loads(s) for s in text.splitlines() if s.strip()]
        if path.suffix == ".jsonl"
        else json.loads(text)
    )


class AtomClient:
    def __init__(self, base_url, api_key, timeout=30):
        self.url = base_url.rstrip("/")
        self.key = api_key
        self.timeout = timeout

    def request(self, path, body=None):
        data = json.dumps(body, ensure_ascii=False).encode() if body else None
        req = urllib.request.Request(
            self.url + "/api/" + path,
            data,
            {"x-api-key": self.key, "Content-Type": "application/json"},
            method="PATCH" if body else "GET",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as response:
            return json.loads(response.read() or b"null")

    def fetch_tree(self):
        return normalize(self.request("tree"), self.fetch_children)

    def fetch_children(self, node_id):
        return normalize(self.request(f"tree/{node_id}/children"), self.fetch_children)

    def update_card_tags(self, card_id, tags, expected_version):
        return self.request(
            "cards/" + card_id, dict(tags=tags, expected_version=expected_version)
        )
