import json
from collections import Counter
from urllib.parse import quote

from .manifest import now
from .sanitizer import verify_no_excluded_leaks


def degrees(edges):
    return Counter(e[k] for e in edges for k in ("source", "target"))


def build(docs, links, repo):
    base = f"https://github.com/{repo['owner']}/{repo['name']}"
    raw = f"https://raw.githubusercontent.com/{repo['owner']}/{repo['name']}/{repo['branch']}"
    links.update((d.parent.id, d.id, "hierarchy") for d in docs if d.parent)
    edges = [dict(source=a, target=b, type=k, label=k) for a, b, k in sorted(links)]
    degree = degrees(edges)
    nodes = []
    for d in docs:
        m = d.meta
        path = quote(d.path)
        nodes.append(
            dict(
                id=d.id,
                nodeId=d.id,
                cardId=d.node.card_id,
                slug=d.slug,
                title=m["title"],
                category=m["category"],
                subcategory=m["subcategory"],
                summary=str(m["description"] or d.body)[:200],
                tags=m["tags"],
                markdownPath=d.path,
                githubUrl=f"{base}/blob/{repo['branch']}/{path}",
                rawUrl=f"{raw}/{path}",
                parentId=d.parent.id if d.parent else None,
                depth=d.depth,
                charCount=len(d.body),
                degree=degree[d.id],
                updatedAt=m["updated_at"],
            )
        )
    cats = Counter(n["category"] for n in nodes)
    return dict(
        schemaVersion="1.0",
        generatedAt=now(),
        repo=dict(repo, baseUrl=base, rawBaseUrl=raw),
        stats=dict(nodeCount=len(nodes), edgeCount=len(edges), categories=cats),
        categories=[dict(id=k, label=k, count=v) for k, v in cats.items()],
        nodes=nodes,
        edges=edges,
    )


def validate_graph(graph, out_dir, excluded_ids):
    verify_no_excluded_leaks(json.dumps(graph, ensure_ascii=False), excluded_ids)
    degree = degrees(graph["edges"])
    ids = {n["id"] for n in graph["nodes"]}
    if degree.keys() - ids or len(ids) != graph["stats"]["nodeCount"]:
        raise ValueError("그래프 노드 누락")
    for n in graph["nodes"]:
        if (
            n["degree"] != degree[n["id"]]
            or not (out_dir / n["markdownPath"]).is_file()
        ):
            raise ValueError("그래프 연결 수 또는 문서 오류")
