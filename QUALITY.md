# How I check the projects · 验证说明

[Projects](PROJECTS.md) · [中文目录](PROJECTS.zh-CN.md)

## Reliability snapshot

| What to check | Where to start |
| --- | --- |
| The 26 offline apps | Run `python scripts/check_profile_docs.py` here. It checks the ZIP, SHA-256, inventory, local artwork and both project directories. It does not launch the apps. |
| The river scroll | In [Git 上河图](https://github.com/duyuuu2159/git-shanghetu), run `node --test`. Render a local example with `node cli.js zhang-zeduan --sample`. |
| Agent histories | In [AgentNest](https://github.com/duyuuu2159/yuchao), use the demo dataset before indexing personal sessions. |
| File moves | In [CacheLift](https://github.com/duyuuu2159/opensource-lab/tree/main/kits/cachelift), use the preview first. Test moves and rollback on disposable data. |

在本仓库运行 `python scripts/check_profile_docs.py`，可核对中英文目录、图片和工具箱压缩包。它不会运行 26 个应用。各仓库的测试范围、平台限制和当前状态以对应的文档及检查记录为准。

## Artwork

The jumping koi adapts twelve frames of **Rising Tide** from [Inkmotion](https://github.com/duyuuu2159/duyu-offline/tree/main/apps/inkmotion) ([license](assets/license-inkmotion.txt)). The river panoramas are snapshots generated with [Git 上河图](https://github.com/duyuuu2159/git-shanghetu) from a selection of public repositories ([license](assets/license-git-shanghetu.txt)). Screenshots show the linked projects; [Yuguang Canvas](assets/license-yuguang-canvas.txt) is shown in Chinese.

The [AgentNest](assets/license-yuchao.txt) overview uses its project documentation screenshot.

## Catalog maintenance · 目录维护

The home page groups projects by what visitors can do. Keep each project in exactly one section in [catalog.json](catalog.json), in the same order in both catalogs. The offline group must exactly match the published ZIP. Only link public destinations; keep future service plans and deployment configuration outside this repository.

新增项目时同步更新 catalog.json、两份目录与首页数量。服务端产品独立维护，同一产品的多地区部署不重复上架。尚未公开的服务不放占位链接。
