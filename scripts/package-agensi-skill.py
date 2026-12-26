#!/usr/bin/env python3
"""Build a marketplace-ready Agensi ZIP with SKILL.md at archive root."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys
import zipfile

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE = REPO_ROOT / "agensi-skill"
REQUIRED = (
    "SKILL.md",
    "README.md",
    "PACKAGE-METADATA.md",
    "references/event-contract.md",
    "examples/sample-session.md",
)


def build(output: Path) -> int:
    missing = [name for name in REQUIRED if not (SOURCE / name).is_file()]
    if missing:
        print("FAIL: arquivos obrigatórios ausentes: " + ", ".join(missing))
        return 1

    output.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(path for path in SOURCE.rglob("*") if path.is_file())
    if not files:
        print("FAIL: pacote vazio")
        return 1

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(SOURCE).as_posix()
            info = zipfile.ZipInfo(relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())

    with zipfile.ZipFile(output, "r") as archive:
        names = set(archive.namelist())
        bad = archive.testzip()
        missing_after = [name for name in REQUIRED if name not in names]
        if bad or missing_after or "SKILL.md" not in names:
            print(f"FAIL: ZIP inválido; bad={bad}; ausentes={missing_after}")
            return 1
        if any(name.startswith("agensi-skill/") for name in names):
            print("FAIL: conteúdo está aninhado; SKILL.md deve ficar na raiz do ZIP")
            return 1
        print(f"PASS: {output}; {len(names)} arquivos; SKILL.md na raiz; integridade ZIP aprovada")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "dist" / "game-copilot-architect-1.5.0.zip",
        help="caminho do ZIP de distribuição",
    )
    args = parser.parse_args()
    output = args.output if args.output.is_absolute() else REPO_ROOT / args.output
    return build(output)


if __name__ == "__main__":
    sys.exit(main())
