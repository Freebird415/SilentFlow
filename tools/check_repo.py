#!/usr/bin/env python3
"""SilentFlow 仓库自检：必备文件、Markdown 链接、疑似秘密、大文件、临时产物、占位符、编码、TODO。

用法：
    python tools/check_repo.py
    python tools/check_repo.py --links-only
    python tools/check_repo.py --strict

退出码：0 = 无 error（--strict 时连 warning 也算失败）；1 = 有问题；2 = 无法运行。
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {
    ".git", "build", "dist", "node_modules", "__pycache__",
    ".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "venv",
    ".cache", ".idea", ".vscode",
}

# 官方参考资料（datasheet/PPT/手册）允许 5–20MB；仍禁止 >20MB
OFFICIAL_REF_PREFIX = "参考资料/原文件/"

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
TEXT_EXTS = {
    ".md", ".py", ".csv", ".json", ".jsonl", ".yml", ".yaml",
    ".ini", ".cfg", ".txt", ".sh", ".bat", ".ps1", ".tex",
}
SECRET_EXTS = {
    ".py", ".ini", ".json", ".yaml", ".yml", ".env", ".conf",
    ".cfg", ".txt", ".sh", ".bat", ".ps1",
}
SECRET_PATTERNS = [
    ("password", re.compile(r"(?i)\b(password|passwd|pwd)\b\s*[:=]\s*[\"'][^\"']{3,}[\"']")),
    ("token", re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|auth[_-]?token|secret)\b"
                         r"\s*[:=]\s*[\"'][A-Za-z0-9_\-./+]{8,}[\"']")),
    ("private_key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]
FORBIDDEN_TRACKED = [
    re.compile(r"(^|/)\.env$"),
    re.compile(r"(^|/)secrets\.(h|hpp|py|json|yml|yaml)$"),
    re.compile(r"\.(pem|key|p12|pfx)$"),
    re.compile(r"(^|/)id_rsa$"),
    re.compile(r"(^|/)\.git-credentials$"),
]
BUILD_ARTIFACT = [
    re.compile(r"(^|/)(build|dist|__pycache__|\.venv|venv)/"),
    re.compile(r"(^|/)(\.reasonix|\.codebuddy|\.cursor|\.claude)/"),
    re.compile(r"\.(pyc|pyo|o|obj|bin|hex|elf|map)$"),
    re.compile(r"(^|/)(Thumbs\.db|desktop\.ini|\.DS_Store)$"),
    re.compile(r"(^|/)~\$"),
    re.compile(r"\.(tmp|bak|autosave)$"),
]

REQUIRED = [
    "README.md",
    "AGENTS.md",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    "拉取.bat",
    "提交.bat",
    "工具箱.bat",
    "docs/README.md",
    "docs/agent对接.md",
    "docs/技术约定.md",
    "docs/硬件设计规范.md",
    "docs/测试与取证.md",
    "docs/工具链与环境.md",
    "docs/文档维护.md",
    "docs/项目整理.md",
    "docs/交付与开源.md",
    "hardware/README.md",
    "hardware/接口与测试点.md",
    "hardware/设计复核_20261209.md",
    "hardware/schematic/README.md",
    "hardware/schematic/基准设计.md",
    "hardware/schematic/完整电气设计_20261209.md",
    "hardware/schematic/电气连接表.csv",
    "hardware/schematic/ERC检查清单.md",
    "hardware/schematic/原理图说明.md",
    "hardware/schematic/ERC报告_20261209.md",
    "handoff/README.md",
    "handoff/原理图任务卡.md",
    "handoff/绘图注意事项.md",
    "handoff/验收清单.md",
    "handoff/Codex提示词.md",
    "handoff/v2_重做任务书.md",
    "handoff/WZL_v2_工作说明.md",
    "handoff/WZL_v2_执行单.md",
    "handoff/v2_最终交付清单.md",
    "handoff/PCB布线评审_任务卡.md",
    "handoff/PCB布线评审_WZL_20261210.md",
    "handoff/PCB布线评审_复核_任务卡.md",
    "handoff/PCB布线评审_WZL_复核_20261210.md",
    "handoff/v2_收到成果后的验收流程.md",
    "handoff/硬件技术交接_20261214.md",
    "handoff/现有元件重画方案_20261214.md",
    "handoff/v3_重画交接.md",
    "handoff/CODEX_当前状态与待办_20261223.md",
    "handoff/PCB布线评审_v3_2L_任务卡.md",
    "handoff/PCB布线评审_WZL_v3_2L_20261214.md",
    "handoff/PCB布线评审_v3_2L_v2_任务卡.md",
    "handoff/PCB布线评审_WZL_v3_2L_v2_20261214.md",
    "hardware/pcb/exchange/SilentFlow_v3_2L_20261214.epro2",
    "hardware/pcb/exchange/SilentFlow_v3_2L_v2_20261214.epro2",
    "hardware/schematic/incoming/README.md",
    "hardware/bom/现有元件完整清单_20261214.xlsx",
    "hardware/bom/现有元件清单_填写版_20261214.xlsx",
    "hardware/bom/焊接元件清单_20261214.pdf",
    "hardware/schematic/archive/SCH_Schematic1_2026-12-13.pdf",
    "handoff/v1.0_审核意见.md",
    "handoff/留言板.md",
    "hardware/schematic/SilentFlow_SCH_v0.1.pdf",
    "hardware/schematic/SilentFlow_SCH_v0.1.png",
    "hardware/pcb/README.md",
    "hardware/pcb/布局计划_20261209.md",
    "hardware/pcb/MP4420A_手册摘要.md",
    "hardware/pcb/exchange/README.md",
    "hardware/pcb/布局坐标_20261209.md",
    "hardware/pcb/走线规范_20261209.md",
    "hardware/pcb/布局示意图_20261209.svg",
    "hardware/simulation/README.md",
    "hardware/bom/README.md",
    "hardware/bom/采购规则_20261208.md",
    "hardware/bom/BOM_基准版.csv",
    "hardware/设计计算/README.md",
    "hardware/设计计算/divider.py",
    "hardware/release/README.md",
    "test/README.md",
    "test/plan/测试计划.md",
    "test/data/README.md",
    "test/reports/README.md",
    "tools/README.md",
    "tools/check_repo.py",
    "tools/check_netlist.py",
    "tools/tests/test_check_netlist.py",
    "项目记录/README.md",
    "项目记录/决策登记.md",
    "项目记录/进度.md",
    "项目记录/经验与踩坑.md",
    "项目记录/风险与待确认.md",
    "计划和任务/README.md",
    "计划和任务/任务清单.md",
    "计划和任务/12月09日冲刺.md",
    "参考资料/README.md",
    "参考资料/原文件/README.md",
    "参考资料/原文件/赛题原文.md",
    "logs/README.md",
    "交付/README.md",
]


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        files.append(path)
    return files


def git_files() -> list[str] | None:
    """已跟踪 + 未忽略的未跟踪文件（预提交检查也能覆盖新文件）。"""
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True,
        ).stdout
    except Exception:
        return None
    return [p for p in out.decode("utf-8", "replace").split("\0") if p]


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def check_links() -> list[str]:
    errors: list[str] = []
    for path in iter_files():
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"link: {rel}: not valid UTF-8")
            continue
        for match in LINK_RE.finditer(strip_code(text)):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if target.startswith(("http://", "https://", "mailto:", "tel:",
                                  "data:", "ftp:", "#")):
                continue
            if "{{" in target or "}}" in target:
                continue
            target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target:
                continue
            if target.startswith("/"):
                errors.append(f"link: {rel}: absolute path not allowed: {target}")
                continue
            dest = (path.parent / target).resolve()
            try:
                dest.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"link: {rel}: escapes repo: {target}")
                continue
            if not dest.exists():
                errors.append(f"link: {rel}: missing target: {target}")
    return errors


def check_secrets(tracked: list[str] | None) -> list[str]:
    errors: list[str] = []
    files = [ROOT / p for p in tracked] if tracked is not None else iter_files()
    for path in files:
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if tracked is not None and any(p.search(rel) for p in FORBIDDEN_TRACKED):
            errors.append(f"secret: tracked forbidden file: {rel}")
        if path.suffix.lower() not in SECRET_EXTS:
            continue
        if rel.startswith(("docs/", "tools/check_repo.py", "tools/tests/")):
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(lines, 1):
            for name, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"secret: {rel}:{lineno}: possible {name}")
    return errors


def check_artifacts(tracked: list[str] | None) -> list[str]:
    if tracked is None:
        return []
    errors: list[str] = []
    for rel in tracked:
        if any(p.search(rel) for p in BUILD_ARTIFACT):
            errors.append(f"artifact: tracked build/editor artifact: {rel}")
    return errors


def check_large(tracked: list[str] | None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    files = [ROOT / p for p in tracked] if tracked is not None else iter_files()
    for path in files:
        if not path.is_file():
            continue
        size = path.stat().st_size
        rel = path.relative_to(ROOT).as_posix()
        if size > 20 * 1024 * 1024:
            errors.append(f"large: {rel}: {size / 1048576:.1f} MB (>20MB)")
        elif size > 5 * 1024 * 1024 and not rel.startswith(OFFICIAL_REF_PREFIX):
            warnings.append(f"large: {rel}: {size / 1048576:.1f} MB (>5MB)")
    return errors, warnings


def check_placeholders() -> list[str]:
    errors: list[str] = []
    for path in iter_files():
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(("docs/", "tools/")):
            continue
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "{{" in text and "}}" in text:
            errors.append(f"placeholder: {rel}: contains {{{{...}}}}")
    return errors


def check_encoding() -> list[str]:
    errors: list[str] = []
    for path in iter_files():
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        # Windows 批处理按约定使用 GBK，不参与 UTF-8 编码检查
        if path.suffix.lower() in {".bat", ".ps1"}:
            continue
        try:
            path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"encoding: {path.relative_to(ROOT)}: not UTF-8")
    return errors


def check_required() -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"required: missing {rel}")
    return errors


def check_todos() -> list[str]:
    warnings: list[str] = []
    source_exts = {".py", ".sh", ".bat", ".ps1", ".ini", ".json", ".yaml", ".yml"}
    for path in iter_files():
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() not in source_exts:
            continue
        if rel == "tools/check_repo.py":
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(lines, 1):
            if re.search(r"\b(TODO|FIXME|XXX)\b", line):
                warnings.append(f"todo: {rel}:{lineno}")
    return warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SilentFlow repo self-check")
    parser.add_argument("--links-only", action="store_true", help="only check markdown links")
    parser.add_argument("--strict", action="store_true", help="warnings also fail")
    parser.add_argument("--quiet", action="store_true", help="only print problems")
    args = parser.parse_args(argv)

    tracked = git_files()
    errors: list[str] = []
    warnings: list[str] = []

    if tracked is None:
        warnings.append("git: not a git repository; scanning working tree")

    errors += check_links()
    if not args.links_only:
        errors += check_secrets(tracked)
        errors += check_artifacts(tracked)
        large_errors, large_warnings = check_large(tracked)
        errors += large_errors
        warnings += large_warnings
        errors += check_placeholders()
        errors += check_encoding()
        errors += check_required()
        warnings += check_todos()

    if not args.quiet:
        print(f"checked: {ROOT}")
        print(f"git files: {len(tracked) if tracked is not None else 'n/a'}")
        print(f"errors: {len(errors)}  warnings: {len(warnings)}")

    for item in errors:
        print(f"ERROR  {item}")
    for item in warnings:
        print(f"WARN   {item}")

    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
