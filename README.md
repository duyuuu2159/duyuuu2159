<img src="./assets/hero-en.webp" width="100%" alt="Duyu: small tools that work offline. A moonlit village by the water, illustration from LanternLoop">

I build small, useful software that stays understandable after the demo: local-first utilities, focused CLI tools, and lightweight web apps that work without an account or a backend when they do not need one.

[简体中文](./README.zh-CN.md) · [中文项目目录](./PROJECTS.zh-CN.md) · [Project directory](./PROJECTS.md)

## Start here

| Interactive work (run locally) | Technical depth |
| :--- | :--- |
| [**TopoQuilt**](https://github.com/duyuuu2159/topoquilt) — contour-map studio with editable layers and SVG/PNG export | [**CacheLift**](https://github.com/duyuuu2159/cachelift) — verified Windows cache relocation with rollback and a transaction journal |
| [**PrismPress**](https://github.com/duyuuu2159/prismpress) — offline photo color separation and print preview | [**Yuchao**](https://github.com/duyuuu2159/yuchao) — local-first AI-agent session workspace backed by SQLite |
| [**LanternLoop**](https://github.com/duyuuu2159/lanternloop) — closed-loop village puzzle with a deliberately small, cozy scope | [**OpenSourceLab**](https://github.com/duyuuu2159/opensource-lab) — 35 independent Python CLIs, standard-library-only and tested |

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/lanternloop"><img src="./assets/work/lanternloop-en.webp" width="100%" alt="LanternLoop screenshot"></a>

**[LanternLoop](https://github.com/duyuuu2159/lanternloop)**<br>Draw one closed loop and light the whole village

</td>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/prismpress"><img src="./assets/work/prismpress-en.webp" width="100%" alt="PrismPress screenshot"></a>

**[PrismPress](https://github.com/duyuuu2159/prismpress)**<br>Split a photo into print plates and preview the ink overlap

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/frameport"><img src="./assets/work/frameport-en.webp" width="100%" alt="FramePort screenshot"></a>

**[FramePort](https://github.com/duyuuu2159/frameport)**<br>Turn a local video into a storyboard with timecodes

</td>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/driftregatta"><img src="./assets/work/driftregatta-en.webp" width="100%" alt="DriftRegatta screenshot"></a>

**[DriftRegatta](https://github.com/duyuuu2159/driftregatta)**<br>Set the wind markers and bring each boat to its lighthouse

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/topoquilt"><img src="./assets/work/topoquilt-en.webp" width="100%" alt="TopoQuilt screenshot"></a>

**[TopoQuilt](https://github.com/duyuuu2159/topoquilt)**<br>Make a contour poster from elevation data

</td>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/reliefmint"><img src="./assets/work/reliefmint-en.webp" width="100%" alt="ReliefMint screenshot"></a>

**[ReliefMint](https://github.com/duyuuu2159/reliefmint)**<br>Turn a photo into a relief you can 3D print

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/inkmotion"><img src="./assets/work/inkmotion-en.webp" width="100%" alt="Inkmotion screenshot"></a>

**[Inkmotion](https://github.com/duyuuu2159/inkmotion)**<br>Draw frame by frame until the koi swims

</td>
<td width="50%" valign="top">
<a href="https://github.com/duyuuu2159/foldcrate"><img src="./assets/work/foldcrate-en.webp" width="100%" alt="FoldCrate screenshot"></a>

**[FoldCrate](https://github.com/duyuuu2159/foldcrate)**<br>Enter a size, get a box template with cut and fold lines

</td>
</tr>
</table>

## Offline toolbox

<a href="https://github.com/duyuuu2159/duyuuu2159/raw/refs/heads/main/downloads/duyu-offline-zh.zip"><img src="./assets/toolbox.webp" width="100%" alt="Home screen of the offline toolbox, listing 26 tools and games in Chinese"></a>

**[下载中文离线工具箱 · 26 款工具与小游戏（ZIP，2.5 MiB）](https://github.com/duyuuu2159/duyuuu2159/raw/refs/heads/main/downloads/duyu-offline-zh.zip)** · [SHA-256](https://github.com/duyuuu2159/duyuuu2159/blob/main/downloads/duyu-offline-zh.zip.sha256)

完整解压后，用桌面浏览器打开 `index.html`。无需安装、登录或启动服务器。

Extract the full archive and open `index.html` in a desktop browser. The launcher opens all 26 apps in Chinese.

## More tools

| Project | What it does | Stack |
| :--- | :--- | :--- |
| [Yuchao](https://github.com/duyuuu2159/yuchao) | Local-first workspace for browsing, searching, and organizing AI-agent sessions | TypeScript · SQLite |
| [EnvLedger](https://github.com/duyuuu2159/envledger) | Reproducible environment fingerprints for CI, bug reports, and drift audits | Python · CLI |
| [FridgeFlow](https://github.com/duyuuu2159/fridgeflow) | A pantry-sorting mini-game that turns “use first” decisions into less food waste | JavaScript · PWA |
| [CaptionForge](https://github.com/duyuuu2159/captionforge) | Two-anchor subtitle timing correction with readability checks and reports | Python · media tooling |
| [RepoMeter](https://github.com/duyuuu2159/repometer) | Git size budgets and snapshot reports that explain what made a repository heavier | Python · Git |
| [FairCoil](https://github.com/duyuuu2159/faircoil) | Fair multi-round seating plans that minimize repeat pairings and export route cards | Python · optimization |

**[Browse all 42 public projects by use case](./PROJECTS.md)**

## Principles

- **Local-first by default.** Keep data close to the user and make the happy path work offline.
- **Evidence over vibes.** Tests, fixtures, reproducible commands, and honest failure modes.
- **Small surface area.** Focused tools with clear inputs, outputs, and rollback paths.
- **Useful before impressive.** Every feature should save time, reduce friction, or teach something.

Test matrices and verification habits are in the [quality notes](./QUALITY.md). If a project here saves you time, a star or a focused issue is the most useful kind of feedback.

[![Profile checks](https://github.com/duyuuu2159/duyuuu2159/actions/workflows/profile-check.yml/badge.svg)](https://github.com/duyuuu2159/duyuuu2159/actions/workflows/profile-check.yml)
[![MIT licensed](https://img.shields.io/badge/license-MIT-2ea44f.svg)](https://opensource.org/license/mit)
