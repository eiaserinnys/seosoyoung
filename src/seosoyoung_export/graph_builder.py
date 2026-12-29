import json
from collections import Counter
from urllib.parse import quote

from .manifest import now
from .sanitizer import verify_no_raw_ids


def degrees(edges):
    return Counter(e[k] for e in edges for k in ("source", "target"))


BINDINGS = {
    "rule_root_ids": "alwaysRuleIds",
    "scoped_root_ids": "scopedRuleIds",
    "pinned_skill_root_ids": "pinnedSkillIds",
    "extended_skill_root_ids": "extendedSkillIds",
}


def usage(total, loaded):
    return dict(totalPublicChars=total, savedRatio=1 - loaded / total if total else 0)


def build_profiles(config, bindings, by_id, total):
    definitions = {p["id"]: p for p in config}
    profiles = {}

    def resolve(key, trail):
        if key in profiles:
            return profiles[key]
        if key in trail:
            raise ValueError("프로필 상속 순환")
        p = definitions[key]
        inherits = p.get("inherits_from", [])
        sources = [resolve(parent, trail + [key]) for parent in inherits] + [
            bindings[key]
        ]
        groups = {
            field: list(dict.fromkeys(i for source in sources for i in source[field]))
            for field in BINDINGS.values()
        }
        always = sum(by_id[i]["charCount"] for i in groups["alwaysRuleIds"])
        index = sum(by_id[i]["frontmatterChars"] for i in groups["pinnedSkillIds"])
        profiles[key] = dict(
            id=key,
            label=p["label"],
            inheritsFrom=inherits,
            **groups,
            alwaysChars=always,
            frontmatterIndexChars=index,
            initialInjectedChars=always + index,
            **usage(total, always + index),
        )
        return profiles[key]

    return [resolve(key, []) for key in definitions]


def scenarios(config, profiles, by_id, edges, total):
    slugs = {n["slug"]: i for i, n in by_id.items() if n["category"] != "rule"}
    result = []
    for s in config:
        p = profiles[s["profile_id"]]
        active = dict.fromkeys(p["alwaysRuleIds"])
        steps = []
        for step in s["steps"]:
            active.update(dict.fromkeys(slugs[k] for k in step["slugs"] if k in slugs))
            loaded = sum(by_id[i]["charCount"] for i in active)
            loaded += sum(
                by_id[i]["frontmatterChars"]
                for i in p["pinnedSkillIds"]
                if i not in active
            )
            steps.append(
                dict(
                    id=step["id"],
                    headline=step["headline"],
                    caption=step["caption"],
                    activeNodeIds=list(active),
                    activeEdges=[
                        e
                        for e in edges
                        if e["source"] in active and e["target"] in active
                    ],
                    loadedChars=loaded,
                    **usage(total, loaded),
                )
            )
        result.append(
            dict(id=s["id"], title=s["title"], profileId=p["id"], steps=steps)
        )
    return result


def build(docs, links, cfg, bindings):
    repo = cfg["repo"]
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
                frontmatterChars=len(m["title"]) + len(m.get("description", "")),
                slug=d.slug,
                title=m["title"],
                category=m["category"],
                subcategory=m["subcategory"],
                summary=str(m.get("description") or d.body)[:200],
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
        if m["category"] == "catalog" and any(
            k in m for k in ("axis", "applies_to", "sample_cues")
        ):
            nodes[-1]["catalogMeta"] = dict(
                axis=m.get("axis"),
                appliesTo=m.get("applies_to", []),
                sampleCues=m.get("sample_cues", []),
            )
    by_id = {n["id"]: n for n in nodes}
    total = sum(n["charCount"] for n in nodes)
    profiles = build_profiles(cfg.get("profiles", []), bindings, by_id, total)
    scoped = {i for p in profiles for i in p["scopedRuleIds"]}
    for n in nodes:
        key = n["id"]
        n["profiles"] = [
            p["id"]
            for p in profiles
            if key in p["alwaysRuleIds"] or key in p["pinnedSkillIds"]
        ]
        n["loadMode"] = {
            "catalog": "catalog",
            "rule": "scoped" if key in scoped else "always",
            "skill": "on_demand",
        }[n["category"]]
    cats = Counter(n["category"] for n in nodes)
    return dict(
        schemaVersion="1.1",
        profiles=profiles,
        presentationScenarios=scenarios(
            cfg.get("presentation_scenarios", []),
            {p["id"]: p for p in profiles},
            by_id,
            edges,
            total,
        ),
        generatedAt=now(),
        repo=dict(repo, baseUrl=base, rawBaseUrl=raw),
        stats=dict(nodeCount=len(nodes), edgeCount=len(edges), categories=cats),
        categories=[dict(id=k, label=k, count=v) for k, v in cats.items()],
        nodes=nodes,
        edges=edges,
    )


def validate_graph(graph, out_dir, excluded_ids):
    verify_no_raw_ids(json.dumps(graph, ensure_ascii=False), excluded_ids)
    degree = degrees(graph["edges"])
    ids = {n["id"] for n in graph["nodes"]}
    if degree.keys() - ids or len(ids) != graph["stats"]["nodeCount"]:
        raise ValueError("그래프 노드 누락")
    profiles = {p["id"] for p in graph["profiles"]}
    if graph["schemaVersion"] != "1.1" or len(ids) != len(graph["nodes"]):
        raise ValueError("그래프 형식 오류")
    for p in graph["profiles"]:
        if set(p["inheritsFrom"]) - profiles or any(
            set(p[k]) - ids for k in BINDINGS.values()
        ):
            raise ValueError("프로필 연결 오류")
    for s in graph["presentationScenarios"]:
        if s["profileId"] not in profiles:
            raise ValueError("시나리오 프로필 오류")
        for step in s["steps"]:
            if set(step["activeNodeIds"]) - ids or any(
                e not in graph["edges"] for e in step["activeEdges"]
            ):
                raise ValueError("시나리오 연결 오류")
    for n in graph["nodes"]:
        if (
            n["parentId"] is not None
            and n["parentId"] not in ids
            or set(n["profiles"]) - profiles
        ):
            raise ValueError("노드 연결 오류")
        if (
            n["degree"] != degree[n["id"]]
            or not (out_dir / n["markdownPath"]).is_file()
        ):
            raise ValueError("그래프 연결 수 또는 문서 오류")
