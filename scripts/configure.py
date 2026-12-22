"""Fill the blueprints with values from .env and write them to build/."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_env(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip("\"'")
    handles = [h.strip().lstrip("@") for h in values.get("COMPETITOR_HANDLES", "").split(",")]
    handles = [h for h in handles if h]
    values["COMPETITOR_HANDLES"] = json.dumps(handles) if handles else ""
    return values


def fill(node, env, missing):
    if isinstance(node, dict):
        return {k: fill(v, env, missing) for k, v in node.items()}
    if isinstance(node, list):
        return [fill(v, env, missing) for v in node]
    match = re.fullmatch(r"REPLACE_([A-Z_]+)", node) if isinstance(node, str) else None
    if not match:
        return node
    if env.get(match[1]):
        return env[match[1]]
    missing.add(match[1])
    return node


def main():
    env_file = ROOT / ".env"
    if not env_file.exists():
        raise SystemExit("No .env file found. Copy .env.example to .env first.")
    env, missing = read_env(env_file), set()
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    for source in sorted((ROOT / "blueprints").glob("*.json")):
        data = fill(json.loads(source.read_text(encoding="utf-8")), env, missing)
        (out / source.name).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Wrote build/{source.name}")
    if missing:
        print("Still missing: " + ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
