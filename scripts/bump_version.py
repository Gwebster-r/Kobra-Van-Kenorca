#!/usr/bin/env python3
"""Update the PEP 723 `# version = "..."` header in kobra_van_kenorca_plugin.py."""
import os
import re
import sys

PLUGIN_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "kobra_van_kenorca_plugin.py",
)
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?$")


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python3 scripts/bump_version.py <version>  (e.g. 1.2.0 or 1.2.0-beta.2)")
        return 2
    ver = sys.argv[1].strip().lstrip("v")
    if not SEMVER_RE.match(ver):
        print(f"Invalid SemVer version: {ver!r}", file=sys.stderr)
        return 1
    with open(PLUGIN_FILE, "r", encoding="utf-8") as f:
        src = f.read()
    patched, n = re.subn(
        r'^(#\s*version\s*=\s*")[^"]+("\s*)$',
        rf"\g<1>{ver}\g<2>",
        src,
        count=1,
        flags=re.M,
    )
    if n != 1:
        print("Could not find `# version = \"...\"` header in kobra_van_kenorca_plugin.py", file=sys.stderr)
        return 1
    with open(PLUGIN_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(patched)
    print(f"Updated kobra_van_kenorca_plugin.py -> version = \"{ver}\"")
    print("\nNext steps:")
    print(f'  git add kobra_van_kenorca_plugin.py && git commit -m "chore: bump version to v{ver}"')
    print(f"  git tag v{ver} && git push && git push origin v{ver}")
    print(
        "  cp kobra_van_kenorca_plugin.py "
        "~/.var/app/com.orcaslicer.OrcaSlicer/config/OrcaSlicer/orca_plugins/kobra_van_kenorca_plugin.py/"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
