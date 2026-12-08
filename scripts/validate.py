#!/usr/bin/env python3
"""Validate Sanplay's data.json against CURATION.md rules."""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"


def main() -> int:
    errors = []
    warnings = []

    raw = DATA.read_text(encoding="utf-8")
    d = json.loads(raw)
    themes = d.get("themes", [])
    videos = d.get("videos", [])

    if not themes or not videos:
        errors.append("data.json must contain non-empty 'themes' and 'videos'")
        print("\n".join(errors), file=sys.stderr)
        return 1

    declared_cols = {}
    for t in themes:
        tname = t.get("theme", "").strip()
        if not tname:
            errors.append("Theme missing 'theme' name")
        for c in t.get("cols", []):
            cname = c.get("name", "").strip()
            if not cname:
                errors.append(f"Collection missing name in theme {tname!r}")
            elif cname in declared_cols:
                errors.append(f"Duplicate collection name: {cname!r}")
            else:
                declared_cols[cname] = 0

    seen_ids = set()
    tag_counts = collections.Counter()

    for i, v in enumerate(videos):
        vid = v.get("id", "")
        if not vid:
            errors.append(f"Video #{i} missing id")
            continue
        if vid in seen_ids:
            errors.append(f"Duplicate video id: {vid}")
        seen_ids.add(vid)

        for req in ("title", "channel", "row", "desc"):
            if not isinstance(v.get(req), str) or not v[req].strip():
                errors.append(f"{vid}: missing or empty '{req}'")

        row = v.get("row", "")
        if row in declared_cols:
            declared_cols[row] += 1
        else:
            errors.append(f"{vid}: row {row!r} not declared in themes")

        desc = v.get("desc", "").strip()
        if len(desc) > 520:
            warnings.append(f"{vid}: long description ({len(desc)} chars)")

        tags = v.get("tags", [])
        if not isinstance(tags, list) or not tags:
            errors.append(f"{vid}: missing tags")
        else:
            for tag in tags:
                if not isinstance(tag, str) or not tag.strip():
                    errors.append(f"{vid}: invalid tag {tag!r}")
                else:
                    tag_counts[tag] += 1

        links = v.get("links", [])
        if not isinstance(links, list) or len(links) < 5:
            errors.append(f"{vid}: expected >= 5 Read More links, got {len(links)}")
        else:
            urls = [l.get("u", "") for l in links if isinstance(l, dict)]
            if len(set(urls)) < 5:
                errors.append(f"{vid}: duplicate Read More link URLs")
            for u in urls:
                if not u.startswith("https://"):
                    errors.append(f"{vid}: non-https Read More URL: {u!r}")

    empty_cols = [c for c, n in declared_cols.items() if n == 0]
    if empty_cols:
        errors.append(f"Empty collections ({len(empty_cols)}): {empty_cols}")

    singletons = [t for t, n in tag_counts.items() if n < 2]
    if singletons:
        errors.append(f"Singleton tags ({len(singletons)}): {singletons[:10]}")

    # Check index.html references data.json cleanly
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    if not re.search(r"fetch\('data\.json\?v='", html):
        errors.append("index.html missing cache-busted data.json fetch")

    print(
        f"Validated {len(videos)} videos across {len(declared_cols)} collections "
        f"({len(themes)} themes, {len(tag_counts)} shared tags)."
    )
    if warnings:
        print(f"Warnings ({len(warnings)}): " + "; ".join(warnings[:5]))
    if errors:
        print(f"FAILED with {len(errors)} error(s):", file=sys.stderr)
        for e in errors[:25]:
            print("  -", e, file=sys.stderr)
        return 1

    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
