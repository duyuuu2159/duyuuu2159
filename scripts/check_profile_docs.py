from __future__ import annotations

import hashlib
import json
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
GROUPS = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
EXPECTED_REPOSITORIES = set().union(*GROUPS.values())
if len(EXPECTED_REPOSITORIES) != sum(map(len, GROUPS.values())):
    raise ValueError("Do not assign one project to two collections")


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
        if apps != set(GROUPS["offline"]):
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


def project_target(name: str) -> str:
    if name in GROUPS["offline"]:
        return f"duyu-offline/tree/main/apps/{name}"
    if name in GROUPS["cli"] and name != "opensource-lab":
        return f"opensource-lab/tree/main/kits/{name}"
    return name


def main() -> None:
    readme = README.read_text(encoding="utf-8")
    readme_zh = README_ZH.read_text(encoding="utf-8")
    quality = QUALITY.read_text(encoding="utf-8")
    projects = PROJECTS.read_text(encoding="utf-8")
    projects_zh = PROJECTS_ZH.read_text(encoding="utf-8")
    check_downloads(readme, readme_zh)
    for page in (readme, readme_zh):
        for name in GROUPS["products"] + ["duyu-offline", "opensource-lab"]:
            if f"](https://github.com/duyuuu2159/{name})" not in page:
                fail(f"missing main entry: {name}")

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
        r"\(https://github\.com/duyuuu2159/(?P<target>[a-z0-9/-]+)\)"
        r" — .+ \*\(.+\)\*$"
    )
    links: list[str] = []
    for line in projects.splitlines():
        if line.startswith("- [**"):
            match = project_pattern.fullmatch(line)
            if not match:
                fail(f"malformed project entry: {line}")
            if project_target(match.group("name")) != match.group("target"):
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
        r"\(https://github\.com/duyuuu2159/(?P<target>[a-z0-9/-]+)\)"
        r" — .+\*\((?:JavaScript|Python|TypeScript)\)\*$"
    )
    chinese_links: list[str] = []
    for line in projects_zh.splitlines():
        if line.startswith("- [**"):
            match = chinese_project_pattern.fullmatch(line)
            if not match:
                fail(f"malformed Chinese project entry: {line}")
            if project_target(match.group("name")) != match.group("target"):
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
    featured = re.findall(r"\[([A-Za-z0-9]+)\]\(https://github\.com/duyuuu2159/([a-z0-9/-]+)\)", readme_zh)
    if len({slug for _, slug in featured}) < 8:
        fail("add at least eight distinct Chinese quick links")
    for label, target in featured:
        slug = target.rsplit("/", 1)[-1]
        if target != project_target(slug):
            fail(f"incorrect destination: {target}")
        if label.lower() != slug.replace("-", "") or slug not in actual_chinese_repositories:
            fail(f"unknown or mislabeled featured project: {label} / {slug}")
    for catalog in (projects, projects_zh):
        row = next(line for line in catalog.splitlines() if line.startswith("- [**opensource-lab**]"))
        if not re.search(r"\b35 (?:款|standard-library)", row):
            fail("check the OpenSourceLab inventory in both catalogs")

    for language, catalog in (("en",projects),("zh",projects_zh)):
        sections = list(re.finditer(r"^## .+ [(]([0-9]+)[)]$",catalog,re.MULTILINE))
        if len(sections) != len(GROUPS):
            fail(f"{language}: section count does not match catalog.json")
        for i,(slug,expected) in enumerate(GROUPS.items()):
            pos = sections[i]
            end = sections[i+1].start() if i+1 < len(sections) else len(catalog)
            actual = [line.split("**")[1] for line in catalog[pos.end():end].splitlines() if line.startswith("- [**")]
            if int(pos.group(1)) != len(expected) or actual != expected:
                fail(f"{language}: check the order, count and contents of {slug}")
            anchor = f'<a name="{slug}"></a>'
            if catalog.count(anchor) != 1 or catalog.index(anchor) > pos.start() or (i and catalog.index(anchor) < sections[i-1].end()):
                fail(f"{language}: misplaced anchor {slug}")
            entry = readme if language == "en" else readme_zh
            dest = "PROJECTS.md" if language == "en" else "PROJECTS.zh-CN.md"
            if dest+"#"+slug not in entry:
                fail(f"{language}: missing home link to {slug}")

    print(
        f"profile docs: ok ({len(links)} English, {len(chinese_links)} Chinese projects "
        f"across {len(GROUPS)} categories)"
    )


if __name__ == "__main__":
    main()
