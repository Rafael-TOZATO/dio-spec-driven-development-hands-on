#!/usr/bin/env python3
"""Offline quality gate for the Agensi Game Copilot skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "agensi-skill"
REQUIRED = [
    "SKILL.md",
    "README.md",
    "PACKAGE-METADATA.md",
    "references/event-contract.md",
    "examples/sample-session.md",
]
MAX_SCRIPT_BYTES = 20 * 1024
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,})\b"),
    re.compile(r"(?i)\bpassword\s*[:=]\s*['\"][^'\"]{8,}"),
]
def fail(message):
    print(f"FAIL: {message}")
    return 1

def main():
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.is_file():
            return fail(f"arquivo obrigatório ausente: {rel}")
        if path.stat().st_size == 0:
            return fail(f"arquivo vazio: {rel}")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n"):
        return fail("SKILL.md sem frontmatter YAML inicial")
    end = skill.find("\n---\n", 4)
    if end < 0:
        return fail("frontmatter YAML não foi encerrado")
    front = skill[4:end]
    for field in ("name:", "description:", "summary:", "version:"):
        if not re.search(rf"(?m)^{re.escape(field)}\s*\S", front):
            return fail(f"frontmatter sem {field[:-1]}")
    for heading in ("Required operating procedure", "Architecture requirements",
                    "Validation matrix", "Safety and scope boundaries",
                    "Required response format"):
        if heading not in skill:
            return fail(f"seção obrigatória ausente: {heading}")
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in {".exe", ".dll", ".so", ".dylib", ".pyc"}:
            return fail(f"binário não permitido no pacote: {path.relative_to(ROOT)}")
        try:
            data = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return fail(f"arquivo não textual: {path.relative_to(ROOT)}")
        for pattern in SECRET_PATTERNS:
            if pattern.search(data):
                return fail(f"possível segredo em {path.relative_to(ROOT)}")
    print(f"PASS: pacote validado; {len(REQUIRED)} arquivos obrigatórios; conteúdo textual; sem padrões de segredo detectados.")
    print("NOT RUN: scanner oficial e revisão manual da Agensi.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
