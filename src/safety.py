import re
from pathlib import Path

SECRET_PATTERNS = {
    "anthropic_key": r"sk-ant-[A-Za-z0-9_\-]{20,}",
    "openai_key": r"sk-(?:proj-)?[A-Za-z0-9_\-]{20,}",
    "aws_key": r"AKIA[0-9A-Z]{16}",
    "github_token": r"gh[pousr]_[A-Za-z0-9]{36}",
    "private_key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "assignment": r"(?i)\b(?:api[_-]?key|secret|password|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{16,}",
}


def scan_for_secrets(memory_dir: str | Path) -> list[tuple[str, str]]:
    hits = []
    for path in Path(memory_dir).rglob("*.md"):
        text = path.read_text(errors="ignore")
        for name, pattern in SECRET_PATTERNS.items():
            if re.search(pattern, text):
                hits.append((str(path), name))
    return hits