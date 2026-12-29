import re
from fnmatch import fnmatchcase

import yaml


class Redactor:
    def __init__(self, path):
        self.rules = (yaml.safe_load(path.read_text()) or {}) if path else {}
        self.drop_keys = set(self.rules.get("drop_frontmatter_keys", []))

    def text(self, path, text):
        for r in self.rules.get("strip_sections", []):
            if not fnmatchcase(path, r["path_glob"]):
                continue
            kept = []
            depth = 0
            for line in text.splitlines(keepends=True):
                heading = re.match(r"^(#{1,6})\s+(.+)", line)
                if heading and (not depth or len(heading[1]) <= depth):
                    depth = (
                        len(heading[1])
                        if re.search(r["heading_regex"], heading[2])
                        else 0
                    )
                if not depth:
                    kept.append(line)
            text = "".join(kept)
        for r in self.rules.get("strip_lines", []):
            if fnmatchcase(path, r["path_glob"]):
                text = "".join(
                    line
                    for line in text.splitlines(keepends=True)
                    if not re.search(r["regex"], line)
                )
        for r in self.rules.get("replacements", []):
            if fnmatchcase(path, r["path_glob"]):
                text = re.sub(
                    r["regex"],
                    r["replace"],
                    text,
                    flags=re.IGNORECASE if r.get("ignore_case") else 0,
                )
        return text

    def metadata(self, path, meta):
        result = {}
        for key, value in meta.items():
            if key in self.drop_keys and key != "title":
                continue
            if isinstance(value, list):
                value = [self.text(path, str(v)) for v in value]
                value = [v for v in value if v.strip()]
            elif isinstance(value, str):
                value = self.text(path, value)
            result[key] = value
        result["tags"] = [
            tag
            for tag in result.get("tags", [])
            if not any(
                re.search(pattern, tag) for pattern in self.rules.get("drop_tags", [])
            )
        ]
        return result
