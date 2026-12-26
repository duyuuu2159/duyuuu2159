from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
QUALITY = ROOT / "QUALITY.md"
PROJECTS = ROOT / "PROJECTS.md"
PROJECTS_ZH = ROOT / "PROJECTS.zh-CN.md"
README_ZH = ROOT / "README.zh-CN.md"
EXPECTED_REPOSITORIES = {
    "git-shanghetu", "yuguang-canvas",
    "branchglass", "cachelift", "captionforge", "chordharbor", "cuebreeze", "driftregatta",
    "duyu-chat-workbench", "envledger", "faircoil", "flowatlas", "foldcrate",
    "foliofold", "frameport", "fridgeflow", "gridglyph", "inkmotion", "kerfwise",
    "lanternloop", "logweave", "loomlogic", "lorerail", "marginmap", "opensource-lab",
    "prismpress", "pulseweft", "recallpier", "reliefmint", "repometer", "ridgeprint",
    "sheetstitch", "shelfdelta", "shoalpack", "snapfolio", "springyard", "stackgarden",
    "takeboard", "tileloom", "timbregrove", "topoquilt", "tracklens", "weekwheel", "yuchao",
}


def fail(message: str) -> None:
    print(f"profile docs: error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_downloads(readme: str, readme_zh: str) -> None:
    archive = ROOT / "downloads" / "duyu-offline-zh.zip"
    checksum = archive.with_suffix(".zip.sha256")
    prefix = "https://github.com/duyuuu2159/duyuuu2159"
    for doc in (readme, readme_zh):
        for link in (f"{prefix}/raw/refs/heads/main/downloads/{archive.name}",
                     f"{prefix}/blob/main/downloads/{checksum.name}"):
            if f"]({link})" not in doc:
                fail(f"missing download link: {link}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if checksum.read_text(encoding="ascii").strip() != f"{digest}  {archive.name}":
        fail("download SHA-256 mismatch")
    with ZipFile(archive) as bundle:
        names = bundle.namelist()
        if len(names) != len(set(names)) or bundle.testzip() is not None:
            fail("duplicate or damaged entry in offline archive")
        folder = "Duyu-中文离线工具箱/"
        apps = {Path(name).stem for name in names if name.startswith(folder + "apps/") and name.endswith(".html")}
        if len(apps) != 26 or not apps <= EXPECTED_REPOSITORIES:
            fail("offline app inventory mismatch")
        required = {"index.html", "README.txt", "licenses/lucide.txt"}
        for app in apps:
            required.update({f"apps/{app}.html", f"licenses/{app}.txt", f"previews/{app}.webp"})
        if set(names) != {folder + path for path in required}:
            fail("expected one app, license and preview per offline project")
        index = bundle.read(folder + "index.html").decode("utf-8")
        if not all(f"apps/{app}.html" in index for app in apps):
            fail("offline launcher is missing an app")
    print(f"download: ok ({len(apps)} apps, {len(names)} files, SHA-256 {digest})")


def main() -> None:
    readme = README.read_text(encoding="utf-8")
    readme_zh = README_ZH.read_text(encoding="utf-8")
    quality = QUALITY.read_text(encoding="utf-8")
    projects = PROJECTS.read_text(encoding="utf-8")
    projects_zh = PROJECTS_ZH.read_text(encoding="utf-8")
    check_downloads(readme, readme_zh)

    for expected in ("./assets/hero-en.webp", "./QUALITY.md", "./PROJECTS.md"):
        if expected not in readme:
            fail(f"README is missing link {expected}")
    for expected in ("[项目目录](PROJECTS.zh-CN.md)", "[质量说明](QUALITY.md)"):
        if expected not in readme_zh:
            fail(f"Chinese README is missing link {expected}")
    if "Reliability snapshot" not in quality:
        fail("quality guide is missing its reliability section")
    if "currently declare the MIT License" not in projects:
        fail("project directory is missing its license note")

    if "./assets/hero-zh.webp" not in readme_zh:
        fail("Chinese README is missing its banner")
    used: set[Path] = set()
    for doc in (readme, readme_zh, projects, projects_zh):
        for tag in re.findall(r"<(?:img|source) [^>]+>", doc):
            source = re.search(r'(?:src|srcset)="\./(assets/[a-z0-9/-]+\.(?:webp|svg))"', tag)
            if not source or (tag.startswith("<img") and not re.search(r'alt="[^"]+"', tag)):
                fail(f"missing local source or alt text: {tag}")
            image = ROOT / source.group(1)
            header = image.read_bytes()[:12] if image.is_file() else b""
            if image.suffix == ".webp":
                if header[:4] != b"RIFF" or header[8:] != b"WEBP":
                    fail(f"invalid WebP: {image.name}")
            elif not header.startswith(b"<svg "):
                fail(f"invalid SVG: {image.name}")
            used.add(image)
    for doc in (readme, readme_zh, projects, projects_zh):
        if str(len(EXPECTED_REPOSITORIES)) not in doc:
            fail("project count is out of date")
        for anchor in re.findall(r"\]\(#([a-z-]+)\)", doc):
            if f'<a name="{anchor}"></a>' not in doc:
                fail(f"missing navigation anchor: {anchor}")
    unused = {p for p in (ROOT / "assets").rglob("*") if p.suffix in {".webp", ".svg"}} - used
    if unused:
        fail(f"unused images: {sorted(path.name for path in unused)}")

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
    expected_chinese_repositories = EXPECTED_REPOSITORIES
    actual_chinese_repositories = set(chinese_links)
    if actual_chinese_repositories != expected_chinese_repositories:
        missing = sorted(expected_chinese_repositories - actual_chinese_repositories)
        unexpected = sorted(actual_chinese_repositories - expected_chinese_repositories)
        fail(f"Chinese repository set mismatch; missing={missing}, unexpected={unexpected}")

    if "(./README.zh-CN.md)" not in readme or "(./PROJECTS.zh-CN.md)" not in readme:
        fail("English profile is missing Chinese navigation")
    featured = re.findall(r"\[([A-Za-z0-9]+)\]\(https://github\.com/duyuuu2159/([a-z0-9-]+)\)", readme_zh)
    if len({slug for _, slug in featured}) < 8:
        fail("add at least eight distinct Chinese quick links")
    for label, slug in featured:
        if label.lower() != slug or slug not in actual_chinese_repositories:
            fail(f"unknown or mislabeled featured project: {label} / {slug}")
    for catalog in (projects, projects_zh):
        row = next(line for line in catalog.splitlines() if line.startswith("- [**opensource-lab**]"))
        if not re.search(r"\b35 (?:款|standard-library)", row):
            fail("check the OpenSourceLab inventory in both catalogs")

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
