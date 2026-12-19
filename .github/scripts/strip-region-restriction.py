#!/usr/bin/env python3
"""移除上游 PR #3673（中国大陆地区禁用 Minecraft 安装功能）及其后续改动。

上游合并时可能因为冲突重新带回该功能；此脚本在每次同步后幂等地清理：
- 删除区域策略与受限功能相关的文件
- 移除服务注册、接口实现与所有 RestrictedFeatures 调用
- 恢复启动时始终补全 Minecraft 文件的行为
- 删除对应的本地化提示文案
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REMOVED_DIRS = [
    "PCL.Core/App/Region",
]

REMOVED_FILES = [
    "PCL.Core/Platform/IRegionSignalProvider.cs",
    "PCL.Platform/Windows/WindowsRegionSignalProvider.cs",
    "PCL.Platform/Posix/PosixRegionSignalProvider.cs",
    "PCL.Launcher/UI/Bridges/RestrictedFeaturesBridge.cs",
    "PCL.Core.Test/RegionPolicyTest.cs",
]

LEFTOVER_PATTERN = re.compile(
    r"RestrictedFeatures|IRestrictedFeatures|RestrictedFeaturesBridge|"
    r"RegionPolicy|RegionClassification|RegionSignals|"
    r"IRegionSignalProvider|WindowsRegionSignalProvider|PosixRegionSignalProvider|"
    r"Region\.Feature\.|skipClientDownloads"
)


def read_text(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as file:
        return file.read()


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="")


def find_matching_brace(text: str, open_index: int) -> int:
    depth = 0
    index = open_index
    length = len(text)
    state = "code"
    while index < length:
        char = text[index]
        next_char = text[index + 1] if index + 1 < length else ""
        if state == "code":
            if char == "/" and next_char == "/":
                state = "line_comment"
                index += 2
                continue
            if char == "/" and next_char == "*":
                state = "block_comment"
                index += 2
                continue
            if char == "@" and next_char == '"':
                state = "verbatim_string"
                index += 2
                continue
            if char == '"':
                state = "string"
                index += 1
                continue
            if char == "'":
                state = "char"
                index += 1
                continue
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    return index
        elif state == "line_comment":
            if char == "\n":
                state = "code"
        elif state == "block_comment":
            if char == "*" and next_char == "/":
                state = "code"
                index += 2
                continue
        elif state == "string":
            if char == "\\":
                index += 2
                continue
            if char == '"':
                state = "code"
        elif state == "verbatim_string":
            if char == '"' and next_char == '"':
                index += 2
                continue
            if char == '"':
                state = "code"
        elif state == "char":
            if char == "\\":
                index += 2
                continue
            if char == "'":
                state = "code"
        index += 1
    return -1


def _line_start(text: str, position: int) -> int:
    return text.rfind("\n", 0, position) + 1


def _declaration_start(text: str, match_start: int) -> int:
    start = _line_start(text, match_start)
    while start > 0:
        previous_end = start - 1
        previous_start = _line_start(text, previous_end)
        previous_line = text[previous_start:previous_end].strip()
        if previous_line.startswith("///") or previous_line.startswith("["):
            start = previous_start
        else:
            break
    return start


def remove_declaration(text: str, header_pattern: str) -> str:
    match = re.search(header_pattern, text, re.MULTILINE)
    if match is None:
        return text
    open_brace = text.find("{", match.end())
    if open_brace == -1:
        return text
    close_brace = find_matching_brace(text, open_brace)
    if close_brace == -1:
        return text
    start = _declaration_start(text, match.start())
    end = close_brace + 1
    if end < len(text) and text[end] == "\r":
        end += 1
    if end < len(text) and text[end] == "\n":
        end += 1
    while end < len(text) and text[end] in "\r\n":
        end += 1
    # 删除后若前面留下多余空行，保留一个
    while start >= 2 and text[start - 2] == "\n" and text[start - 1] == "\n":
        start -= 1
    return text[:start] + text[end:]


def remove_type(text: str, name: str) -> str:
    pattern = (
        r"^[ \t]*(?:(?:public|internal|private|protected|static|sealed|abstract|partial)\s+)*"
        r"(?:interface|class|struct|record)\s+"
        + re.escape(name)
        + r"\b"
    )
    return remove_declaration(text, pattern)


def remove_method(text: str, name: str) -> str:
    pattern = (
        r"^[ \t]*(?:(?:public|private|protected|internal|static|async|unsafe|partial|virtual|"
        r"override|sealed|extern|new)\s+)*[\w<>\[\],.?]+\s+"
        + re.escape(name)
        + r"\s*\("
    )
    return remove_declaration(text, pattern)


def remove_restricted_checks(text: str) -> str:
    # 组合条件：去掉与 RestrictedFeatures 相关的部分，保留其余判断
    text = re.sub(r"[ \t]*\|\|[ \t]*!RestrictedFeatures\.Check\([^)]*\)", "", text)
    text = re.sub(r"!RestrictedFeatures\.Check\([^)]*\)[ \t]*\|\|[ \t]*", "", text)

    # if (A && !RestrictedFeatures.Check(...)) { ... }
    text = re.sub(
        r"(?ms)^[ \t]*if \([^\n;{}]*!RestrictedFeatures\.Check\([^)]*\)[^\n;{}]*\)\s*\{.*?^\s*\}\s*\r?\n",
        "",
        text,
    )
    # if (A && !RestrictedFeatures.Check(...))\n    statement;
    text = re.sub(
        r"(?ms)^[ \t]*if \([^\n;{}]*!RestrictedFeatures\.Check\([^)]*\)[^\n;{}]*\)\s*\r?\n"
        r"[ \t]*[^\n;{}]+;\s*\r?\n",
        "",
        text,
    )
    # 单行 if (...) return;
    text = re.sub(
        r"(?m)^[ \t]*if \([^\n]*!RestrictedFeatures\.Check\([^)]*\)[^\n]*\)[ \t]*return;[ \t]*\r?\n",
        "",
        text,
    )
    # 抛出取消异常
    text = re.sub(
        r"(?m)^[ \t]*RestrictedFeatures\.ThrowIfRestricted\([^)]*\);\s*\r?\n",
        "",
        text,
    )
    # 兜底：移除仍未清理的 RestrictedFeatures 行
    text = re.sub(r"(?m)^[ \t]*[^\n]*RestrictedFeatures\.[^\n]*\r?\n", "", text)
    return text


def strip_launch_core(text: str) -> str:
    if "skipClientDownloads" not in text:
        return text
    text = re.sub(
        r"(?ms)^([ \t]*)var skipClientDownloads = RestrictedFeatures\.IsRestricted;\s*\r?\n"
        r".*?^\1var launchLoader = _CreateLaunchLoader\(skipClientDownloads\);",
        r"\1var launchLoader = _CreateLaunchLoader();",
        text,
    )
    text = text.replace("_CreateLaunchLoader(bool skipClientDownloads)", "_CreateLaunchLoader()")
    text = text.replace("_CreateLaunchLoader(skipClientDownloads)", "_CreateLaunchLoader()")
    text = text.replace(
        "_CreateGameFileLoaders(bool skipClientDownloads)",
        "_CreateGameFileLoaders()",
    )
    text = text.replace("_CreateGameFileLoaders(skipClientDownloads)", "_CreateGameFileLoaders()")
    newline = "\r\n" if "\r\n" in text else "\n"
    text = re.sub(
        r"(?ms)^([ \t]*)skipClientDownloads\s*\r?\n"
        r"[ \t]*\?\s*\[\]\s*\r?\n"
        r"[ \t]*:\s*GameDownload\.DlClientFix\(\s*\r?\n"
        r"[ \t]*([^\r\n]+),\s*\r?\n"
        r"[ \t]*([^\r\n]+),\s*\r?\n"
        r"[ \t]*([^\r\n]+)\)",
        lambda match: (
            f"{match.group(1)}GameDownload.DlClientFix({newline}"
            f"{match.group(1)}    {match.group(2).strip()},{newline}"
            f"{match.group(1)}    {match.group(3).strip()},{newline}"
            f"{match.group(1)}    {match.group(4).strip()})"
        ),
        text,
    )
    text = re.sub(
        r"(?ms)^([ \t]*)skipClientDownloads\s*\r?\n"
        r"[ \t]*\?\s*\[\]\s*\r?\n"
        r"[ \t]*:\s*(GameDownload\.DlClientFix\()",
        r"\1\2",
        text,
    )
    return text


def strip_services_registration(text: str) -> str:
    return re.sub(
        r"(?ms)^[ \t]*services\.AddSingleton<IRegionSignalProvider>\(.*?\);\s*\r?\n",
        "",
        text,
    )


def strip_platform_module(text: str) -> str:
    return re.sub(
        r"(?m)^[ \t]*public IRegionSignalProvider Region =>[^\n]*\r?\n",
        "",
        text,
    )


def strip_ui_registration(text: str) -> str:
    lines = text.splitlines(keepends=True)
    filtered = [line for line in lines if "IRestrictedFeatures" not in line]
    return "".join(filtered)


def strip_localization_keys(text: str) -> str:
    text = re.sub(
        r'(?m)^[ \t]*<sys:String x:Key="Region\.Feature\.[^"]*">.*?</sys:String>\s*\r?\n',
        "",
        text,
    )
    if "Region.Feature." not in text:
        text = re.sub(
            r"(?m)^[ \t]*<!--\s*Region\s*-->\s*\r?\n(?:\s*\r?\n)?",
            "",
            text,
        )
    return text


def iter_source_files() -> list[Path]:
    files: list[Path] = []
    for directory in sorted(ROOT.glob("PCL.*")):
        if not directory.is_dir():
            continue
        for path in directory.rglob("*"):
            if not path.is_file() or path.suffix not in {".cs", ".axaml", ".xaml"}:
                continue
            if any(part in {"bin", "obj"} for part in path.parts):
                continue
            files.append(path)
    return files


def main() -> int:
    changed = False

    for relative_dir in REMOVED_DIRS:
        directory = ROOT / relative_dir
        if directory.exists():
            for path in sorted(directory.rglob("*"), reverse=True):
                if path.is_file():
                    path.unlink()
            for path in sorted(directory.rglob("*"), reverse=True):
                if path.is_dir():
                    path.rmdir()
            directory.rmdir()
            changed = True
            print(f"removed directory: {relative_dir}")

    for relative_file in REMOVED_FILES:
        path = ROOT / relative_file
        if path.exists():
            path.unlink()
            changed = True
            print(f"removed file: {relative_file}")

    bridges_dir = ROOT / "PCL.Launcher" / "UI" / "Bridges"
    if bridges_dir.exists() and not any(bridges_dir.iterdir()):
        bridges_dir.rmdir()
        changed = True

    file_actions = {
        "PCL.Platform/PlatformServiceRegistration.cs": strip_services_registration,
        "PCL.Core/Platform/PlatformModule.cs": strip_platform_module,
        "PCL.Launcher/Composition/UiServiceRegistration.cs": strip_ui_registration,
        "PCL.Launcher.Core/Launch/Core.cs": strip_launch_core,
    }

    for relative_file, action in file_actions.items():
        path = ROOT / relative_file
        if not path.exists():
            continue
        original = read_text(path)
        updated = action(original)
        if relative_file == "PCL.Launcher.Core/Launch/Core.cs":
            updated = remove_restricted_checks(updated)
        if updated != original:
            write_text(path, updated)
            changed = True
            print(f"updated: {relative_file}")

    log_filter = ROOT / "PCL.Launcher.Core" / "Ui" / "LogFilter.cs"
    if log_filter.exists():
        original = read_text(log_filter)
        updated = remove_type(original, "IRestrictedFeatures")
        updated = remove_type(updated, "RestrictedFeatures")
        updated = remove_restricted_checks(updated)
        updated = updated.rstrip() + "\n"
        if updated != original:
            write_text(log_filter, updated)
            changed = True
            print("updated: PCL.Launcher.Core/Ui/LogFilter.cs")

    download_core = ROOT / "PCL.Launcher.Core" / "Download" / "Core.cs"
    if download_core.exists():
        original = read_text(download_core)
        updated = original
        for method_name in (
            "McClientFilesAvailableLocally",
            "_HasAllLocalLibraries",
            "_HasAllLocalAssets",
        ):
            updated = remove_method(updated, method_name)
        updated = remove_restricted_checks(updated)
        if updated != original:
            write_text(download_core, updated)
            changed = True
            print("updated: PCL.Launcher.Core/Download/Core.cs")

    for path in iter_source_files():
        original = read_text(path)
        updated = original
        updated = strip_launch_core(updated)
        updated = remove_restricted_checks(updated)
        updated = re.sub(r"(?m)^[ \t]*using PCL\.Core\.App\.Region;\s*\r?\n", "", updated)
        if path.suffix in {".axaml", ".xaml"}:
            updated = strip_localization_keys(updated)
        if updated != original:
            write_text(path, updated)
            changed = True
            print(f"updated: {path.relative_to(ROOT).as_posix()}")

    leftovers: list[str] = []
    for path in iter_source_files():
        text = read_text(path)
        for line_number, line in enumerate(text.splitlines(), 1):
            if LEFTOVER_PATTERN.search(line):
                leftovers.append(f"{path.relative_to(ROOT).as_posix()}:{line_number}: {line.strip()}")

    if leftovers:
        print("发现无法自动移除的区域限制残留：", file=sys.stderr)
        print("\n".join(leftovers), file=sys.stderr)
        return 1

    print("区域限制功能已移除" if changed else "区域限制功能未被重新引入，无需修改")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
