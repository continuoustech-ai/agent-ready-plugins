"""Build the ZIP to upload to OpenAI's plugin portal: dist/kanvi-<version>-openai.zip.

Only OpenAI's files, at the archive root: plugin.json, mcp.json, skills/, assets/icon.png. Other apps' files
(.claude-plugin/, .antigravity-plugin/, .mcp.json, mcp_config.json, Antigravity's assets/logo.png) and README.md
(Claude and Antigravity install steps) stay out.
Paths use "/" (PowerShell 5.1's Compress-Archive writes "\", which the portal rejects). Usage, from the repository root:
    python scripts/build_openai_zip.py
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "kanvi"
FILES = ["plugin.json", "mcp.json", "assets/icon.png"]   # icon.png: the logo and composerIcon in plugin.json
DIRS = ["skills"]
FIXED_TIME = (2026, 1, 1, 0, 0, 0)   # same bytes for the same files


def fail(msg: str) -> None:
    sys.exit(f"error: {msg}")


def collect() -> list[Path]:
    paths = [PLUGIN / f for f in FILES]
    for d in DIRS:
        paths += sorted(p for p in (PLUGIN / d).rglob("*") if p.is_file())
    for p in paths:
        if not p.is_file():
            fail(f"missing {p.relative_to(ROOT)}")
        rel = p.relative_to(PLUGIN).as_posix()
        if any(part.startswith(".") for part in rel.split("/")) or rel.endswith(".app.json"):
            fail(f"{rel}: hidden files and app references are not allowed")
    return paths


def check(manifest: dict) -> None:
    ui = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if not str(ui.get(key, "")).startswith("https://"):
            fail(f"interface.{key} must be an https URL")
    for key, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        if not ui.get(key) or len(ui[key]) > limit:
            fail(f"interface.{key} is missing or over {limit} characters")
    for key in ("logo", "composerIcon"):
        if Path(str(ui.get(key, "-"))).as_posix().removeprefix("./") not in FILES:
            fail(f"interface.{key} must be one of the files in the ZIP ({', '.join(FILES)})")
    skill = (PLUGIN / "skills" / "kanvi" / "SKILL.md").read_text(encoding="utf-8")
    skill_version = next((l.split(":", 1)[1].strip() for l in skill.splitlines() if l.startswith("version:")), None)
    if skill_version != manifest["version"]:   # copy the skill from the directory's main first
        fail(f"skill version {skill_version} differs from plugin version {manifest['version']}")
    if "hooks" in manifest:
        fail("hooks are not allowed in a public submission")
    auth = json.loads((PLUGIN / "mcp.json").read_text(encoding="utf-8"))
    for name, server in auth["mcpServers"].items():
        if server.get("headers"):
            fail(f"mcp.json {name}: server headers are rejected; use OAuth")


def main() -> None:
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    check(manifest)
    paths = collect()
    out = ROOT / "dist" / f"{manifest['name']}-{manifest['version']}-openai.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in paths:
            info = zipfile.ZipInfo(p.relative_to(PLUGIN).as_posix(), FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())
    print(f"{out.relative_to(ROOT).as_posix()}: {len(paths)} files")
    for p in paths:
        print("  " + p.relative_to(PLUGIN).as_posix())


if __name__ == "__main__":
    main()
