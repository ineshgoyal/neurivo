"""Check that blueprints are valid, prompts are in sync and no secrets are present."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", "build", "__pycache__"}
SECRETS = {
    "Apify token": r"apify_api_[A-Za-z0-9]{10,}",
    "Google key": r"AIza[\w-]{20,}|\bAQ\.[\w-]{20,}",
    "Slack webhook": r"hooks\.slack\.com/services/\w+",
    "Make webhook": r"hook\.\w+\.make\.com/\w+",
    "Meta token": r"\b(?:EAA|IGAA)\w{20,}",
    "long hex key": r"\b[0-9a-f]{40,}\b",
    "Pixabay key": r"\b\d{6,}-[0-9a-f]{20,}\b",
}


def main():
    errors = []
    prompts = {}
    for path in sorted((ROOT / "blueprints").glob("*.json")):
        flow = json.loads(path.read_text(encoding="utf-8"))["flow"]
        for module in flow:
            for item in module["mapper"].get("variables", []):
                if not item["value"].startswith("REPLACE_"):
                    errors.append(f"{path.name}: {item['name']} is not a placeholder")
            if "systemPrompt" in module["mapper"]:
                name = module["metadata"]["designer"]["name"].lower().replace(" ", "-")
                prompts[name] = module["mapper"]["systemPrompt"]
    for name, text in prompts.items():
        if (ROOT / "prompts" / f"{name}.md").read_text(encoding="utf-8").strip() != text.strip():
            errors.append(f"prompts/{name}.md differs from the blueprint")
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.name == ".env" or SKIP & set(path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        errors += [f"{path.relative_to(ROOT)}: possible {n}" for n, p in SECRETS.items() if re.search(p, text)]
    print("\n".join(errors) or "All checks passed.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
