"""Syntax and compile gate for generated PoCs.

Python is byte-compiled, TypeScript/JavaScript are parsed by the TypeScript compiler API, Go and Rust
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
_ESCAPES = {"n": "\n", "t": "\t", "r": "", '"': '"', "'": "'", "\\": "\\"}


@dataclass(frozen=True)
class PocValidationResult:
    ok: bool
    language: str
    error: str = ""
    # True when the toolchain is missing, so nothing was learned about the code.
    skipped: bool = False

    @property
    def status(self) -> str:
        if not self.ok:
            return "skipped" if self.skipped else "failed"
        return "compile" if self.language in ("go", "rust") else "syntax"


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
            [binary, *cmd[1:]], cwd=cwd,
            env={k: v for k, v in os.environ.items() if k.upper() in {
                "PATH", "HOME", "USERPROFILE", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "LOCALAPPDATA",
                "GOROOT", "GOPATH", "GOCACHE", "CARGO_HOME", "RUSTUP_HOME", "APPDATA",
            }}, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=COMPILE_TIMEOUT, check=False,
        )
    except OSError as error:
        return PocValidationResult(False, language, str(error), skipped=True)
    except subprocess.TimeoutExpired:
        return PocValidationResult(False, language, f"timed out after {COMPILE_TIMEOUT}s", skipped=True)
    detail = "\n".join((done.stderr, done.stdout)).strip().replace(str(cwd) + os.sep, "")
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
                tsc = shutil.which("tsc")
                if not tsc:
                    return PocValidationResult(False, lang, "tsc not available", skipped=True)
                # npm links the CLI on Unix and installs a command shim on Windows.
                cli = Path(tsc).resolve()
                package = cli.parent.parent if cli.parent.name == "bin" else cli.parent / "node_modules/typescript"
                if cli.parent.name == ".bin":
                    package = cli.parent.parent / "typescript"
                cmd = ["node", str(Path(__file__).with_name("parse_typescript.cjs")), str(package), name]
            result = _compile(cmd, lang, root)

    LOGGER.info("[PoCValidator] %s: %s", lang, "ok" if result.ok else result.error[:300])
    return result
