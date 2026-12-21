from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
QUALITY = ROOT / "QUALITY.md"
PROJECTS = ROOT / "PROJECTS.md"
PROJECTS_ZH = ROOT / "PROJECTS.zh-CN.md"
README_ZH = ROOT / "README.zh-CN.md"
BANNER = ROOT / "assets" / "profile-banner.svg"
EXPECTED_REPOSITORIES = {
    "branchglass", "captionforge", "chordharbor", "cuebreeze", "driftregatta",
    "duyu-chat-workbench", "envledger", "faircoil", "flowatlas", "foldcrate",
    "foliofold", "frameport", "fridgeflow", "gridglyph", "inkmotion", "kerfwise",
    "lanternloop", "logweave", "loomlogic", "lorerail", "marginmap", "opensource-lab",
    "prismpress", "pulseweft", "recallpier", "reliefmint", "repometer", "ridgeprint",
    "sheetstitch", "shelfdelta", "shoalpack", "snapfolio", "springyard", "stackgarden",
    "takeboard", "tileloom", "timbregrove", "topoquilt", "tracklens", "weekwheel", "yuchao",
}
# The Chinese catalog intentionally omits this repository; keep every other entry in parity.
CHINESE_EXCLUDED_REPOSITORIES = {"shoalpack"}


def fail(message: str) -> None:
    print(f"profile docs: error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    readme = README.read_text(encoding="utf-8")
    readme_zh = README_ZH.read_text(encoding="utf-8")
    quality = QUALITY.read_text(encoding="utf-8")
    projects = PROJECTS.read_text(encoding="utf-8")
    projects_zh = PROJECTS_ZH.read_text(encoding="utf-8")

    for expected in ("./assets/profile-banner.svg", "./QUALITY.md", "./PROJECTS.md"):
        if expected not in readme:
            fail(f"README is missing link {expected}")
    for expected in ("[项目目录](PROJECTS.zh-CN.md)", "[质量说明](QUALITY.md)"):
        if expected not in readme_zh:
            fail(f"Chinese README is missing link {expected}")
    if "Reliability snapshot" not in quality:
        fail("quality guide is missing its reliability section")
    if "currently declare the MIT License" not in projects:
        fail("project directory is missing its license note")

    try:
        ET.parse(BANNER)
    except (ET.ParseError, OSError) as exc:
        fail(f"banner SVG is invalid: {exc}")

    project_pattern = re.compile(
        r"^- \[\*\*(?P<name>[a-z0-9-]+)\*\*\]"
        r"\(https://github\.com/duyuuu2159/(?P<target>[a-z0-9-]+)\)"
        r" — .+ \*\(.+\)\*$"
    )
    links: list[str] = []
    for line in projects.splitlines():
        if line.startswith("- [**"):
            match = project_pattern.fullmatch(line)
            if not match:
                fail(f"malformed project entry: {line}")
            if match.group("name") != match.group("target"):
                fail(f"project link/name mismatch: {line}")
            links.append(match.group("name"))

    if len(links) != len(set(links)):
        fail("duplicate project links found")
    actual_repositories = set(links)
    if actual_repositories != EXPECTED_REPOSITORIES:
        missing = sorted(EXPECTED_REPOSITORIES - actual_repositories)
        unexpected = sorted(actual_repositories - EXPECTED_REPOSITORIES)
        fail(f"repository set mismatch; missing={missing}, unexpected={unexpected}")

    chinese_project_pattern = re.compile(
        r"^- \[\*\*(?P<name>[a-z0-9-]+)\*\*\]"
        r"\(https://github\.com/duyuuu2159/(?P<target>[a-z0-9-]+)\)"
        r" — .+\*\((?:JavaScript|Python|TypeScript)\)\*$"
    )
    chinese_links: list[str] = []
    for line in projects_zh.splitlines():
        if line.startswith("- [**"):
            match = chinese_project_pattern.fullmatch(line)
            if not match:
                fail(f"malformed Chinese project entry: {line}")
            if match.group("name") != match.group("target"):
                fail(f"Chinese project link/name mismatch: {line}")
            chinese_links.append(match.group("name"))

    if len(chinese_links) != len(set(chinese_links)):
        fail("duplicate Chinese project links found")
    expected_chinese_repositories = EXPECTED_REPOSITORIES - CHINESE_EXCLUDED_REPOSITORIES
    actual_chinese_repositories = set(chinese_links)
    if actual_chinese_repositories != expected_chinese_repositories:
        missing = sorted(expected_chinese_repositories - actual_chinese_repositories)
        unexpected = sorted(actual_chinese_repositories - expected_chinese_repositories)
        fail(f"Chinese repository set mismatch; missing={missing}, unexpected={unexpected}")

    chinese_categories = list(
        re.finditer(r"^## .+ \((\d+)\)$", projects_zh, re.MULTILINE)
    )
    if len(chinese_categories) != 6:
        fail(f"expected 6 Chinese project categories, found {len(chinese_categories)}")
    chinese_category_counts: list[int] = []
    for index, match in enumerate(chinese_categories):
        section_end = (
            chinese_categories[index + 1].start()
            if index + 1 < len(chinese_categories)
            else len(projects_zh)
        )
        declared_count = int(match.group(1))
        actual_count = len(
            re.findall(r"^- \[\*\*", projects_zh[match.end() : section_end], re.MULTILINE)
        )
        if declared_count != actual_count:
            fail(
                f"Chinese category count mismatch: declared {declared_count}, "
                f"found {actual_count}"
            )
        chinese_category_counts.append(declared_count)
    if sum(chinese_category_counts) != len(chinese_links):
        fail("Chinese category totals do not match the project count")

    category_matches = list(
        re.finditer(r"^## .+ \((\d+)\)$", projects, re.MULTILINE)
    )
    if len(category_matches) != 6:
        fail(f"expected 6 project categories, found {len(category_matches)}")

    category_counts: list[int] = []
    for index, match in enumerate(category_matches):
        section_end = (
            category_matches[index + 1].start()
            if index + 1 < len(category_matches)
            else len(projects)
        )
        declared_count = int(match.group(1))
        actual_count = len(
            re.findall(r"^- \[\*\*", projects[match.end() : section_end], re.MULTILINE)
        )
        if declared_count != actual_count:
            fail(
                f"category count mismatch: declared {declared_count}, "
                f"found {actual_count} entries"
            )
        category_counts.append(declared_count)

    if sum(category_counts) != len(links):
        fail("category totals do not match the project count")

    print(
        f"profile docs: ok ({len(links)} English, {len(chinese_links)} Chinese projects "
        f"across {len(category_counts)} categories)"
    )


if __name__ == "__main__":
    main()
