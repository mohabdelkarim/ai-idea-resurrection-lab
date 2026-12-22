"""Syntax and compile gate for generated PoCs.

Python is byte-compiled, TypeScript/JavaScript are parsed by `tsc`, Go and Rust
are compiled. PoC code is never executed.
"""
from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

LOGGER = logging.getLogger(__name__)

SUPPORTED_LANGUAGES = frozenset({"python", "typescript", "javascript", "go", "rust"})
COMPILE_TIMEOUT = 90
# TS1xxx are parser errors. Anything else (unresolved modules, missing types) is
# expected for a standalone sketch and does not mean the file is malformed.
_TS_SYNTAX_ERROR = re.compile(r"error TS1\d{3}:.*")
_ESCAPES = {"n": "\n", "t": "\t", "r": "", '"': '"', "'": "'", "\\": "\\"}


@dataclass(frozen=True)
class PocValidationResult:
    ok: bool
    language: str
    error: str = ""
    # True when the toolchain is missing, so nothing was learned about the code.
    skipped: bool = False


def normalize_code(code: str) -> str:
    """Undo double-escaped output, where a whole file arrives as one line of \\n."""
    source = str(code or "").strip()
    if len(source.splitlines()) <= 3 and source.count("\\n") >= 3:
        source = re.sub(r"\\(.)", lambda m: _ESCAPES.get(m.group(1), m.group(0)), source)
    return source.strip() + "\n" if source.strip() else ""


def _compile(cmd: list[str], language: str, cwd: Path) -> PocValidationResult:
    binary = shutil.which(cmd[0])
    if binary is None:
        return PocValidationResult(False, language, f"{cmd[0]} not available", skipped=True)
    try:
        done = subprocess.run(
            [binary, *cmd[1:]], cwd=cwd, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=COMPILE_TIMEOUT, check=False,
        )
    except subprocess.TimeoutExpired:
        return PocValidationResult(False, language, f"timed out after {COMPILE_TIMEOUT}s", skipped=True)
    detail = (done.stderr.strip() or done.stdout.strip()).replace(str(cwd) + os.sep, "")
    if cmd[0] == "tsc":
        syntax_error = _TS_SYNTAX_ERROR.search(detail)
        return PocValidationResult(syntax_error is None, language, syntax_error.group(0) if syntax_error else "")
    return PocValidationResult(done.returncode == 0, language, detail if done.returncode else "")


def _validate_python(code: str) -> PocValidationResult:
    try:
        compile(code, "main.py", "exec")
    except (SyntaxError, ValueError) as error:
        return PocValidationResult(False, "python", str(error))
    return PocValidationResult(True, "python")


def validate_poc_code(code: str, language: str) -> PocValidationResult:
    lang = str(language or "").strip().lower()
    source = str(code or "").strip()
    if not source:
        return PocValidationResult(False, lang or "unknown", "empty PoC code")
    if lang not in SUPPORTED_LANGUAGES:
        return PocValidationResult(False, lang or "unknown", f"unsupported PoC language '{lang}'")

    if lang == "python":
        result = _validate_python(source)
    else:
        with tempfile.TemporaryDirectory(prefix="poc_") as tmp:
            root = Path(tmp)
            name = {"typescript": "main.ts", "javascript": "main.js", "go": "main.go", "rust": "lib.rs"}[lang]
            # JSX is only legal in .tsx files.
            if lang == "typescript" and re.search(r"</\w|/>", source):
                name = "main.tsx"
            (root / name).write_text(source, encoding="utf-8")
            if lang == "go":
                (root / "go.mod").write_text("module poc\n\ngo 1.22\n", encoding="utf-8")
                cmd = ["go", "build", "-o", os.devnull, "."]
            elif lang == "rust":
                cmd = ["rustc", "--edition", "2021", "--crate-type", "lib", "--emit", "metadata", name]
            else:
                cmd = ["tsc", "--noEmit", "--allowJs", "--skipLibCheck", "--target", "es2022",
                       "--module", "esnext", "--moduleResolution", "bundler", "--jsx", "preserve", name]
            result = _compile(cmd, lang, root)

    LOGGER.info("[PoCValidator] %s: %s", lang, "ok" if result.ok else result.error[:300])
    return result
