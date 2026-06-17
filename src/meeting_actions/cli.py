import argparse
import json
import re
from pathlib import Path

ACTION_RE = re.compile(r"^(?P<owner>[A-Z][A-Za-z0-9_-]+)\s+(?:to|will)\s+(?P<task>.+?)(?:\s+(?:by|due)\s+(?P<due>.+))?$")

def parse_notes(text):
    result = {"decisions": [], "actions": [], "questions": []}
    for raw in text.splitlines():
        line = raw.strip("-* \t")
        if not line:
            continue
        lowered = line.lower()
        if lowered.startswith("decision:"):
            result["decisions"].append(line.split(":", 1)[1].strip())
            continue
        if lowered.startswith("question:"):
            result["questions"].append(line.split(":", 1)[1].strip())
            continue
        match = ACTION_RE.match(line)
        if match:
            result["actions"].append({
                "owner": match.group("owner"),
                "task": match.group("task").strip(),
                "due": (match.group("due") or "").strip() or None,
            })
    return result

def to_markdown(parsed):
    lines = ["# Meeting Follow-up", ""]
    for section, title in [("decisions", "Decisions"), ("actions", "Actions"), ("questions", "Questions")]:
        lines.extend([f"## {title}", ""])
        if not parsed[section]:
            lines.append("- None captured")
        elif section == "actions":
            for item in parsed[section]:
                due = f" due {item['due']}" if item["due"] else ""
                lines.append(f"- {item['owner']}: {item['task']}{due}")
        else:
            lines.extend(f"- {item}" for item in parsed[section])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def main(argv=None):
    parser = argparse.ArgumentParser(description="Extract action items from meeting notes.")
    parser.add_argument("file")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    parsed = parse_notes(Path(args.file).read_text(encoding="utf-8"))
    print(json.dumps(parsed, indent=2) if args.json else to_markdown(parsed))

if __name__ == "__main__":
    main()
