# Duyu · 离线工具与小游戏

[项目目录](PROJECTS.zh-CN.md) · [质量说明](QUALITY.md) · [English](README.md)

我把日常反复遇到的小问题做成可以带走的工具：从冰箱里先用哪样食材，到一场演讲哪段讲得太久。这里也有几款适合休息时玩的小游戏。

**[下载中文离线工具箱 · 26 款工具与小游戏（ZIP，2.5 MiB）](https://github.com/duyuuu2159/duyuuu2159/raw/refs/heads/main/downloads/duyu-offline-zh.zip)** · [SHA-256 校验值](https://github.com/duyuuu2159/duyuuu2159/blob/main/downloads/duyu-offline-zh.zip.sha256)

完整解压后，用桌面浏览器打开 `index.html`，不用安装、登录或启动服务器。按 `/` 搜索用途或格式，例如“冰箱”“分镜”“WAV”；回车打开第一个结果。收藏和存档保存在当前浏览器里，换电脑前请先导出重要内容。

## 按用途选一个

| 想做什么 | 项目 | 能得到什么 |
| :--- | :--- | :--- |
| 整理冰箱 | [FridgeFlow](https://github.com/duyuuu2159/fridgeflow) | 按日期给食材排序，列出要优先使用和需要核对的食材。 |
| 清点 Windows 缓存 | [CacheLift](https://github.com/duyuuu2159/cachelift) | 只读查看开发缓存，估算迁移到另一块盘所需的空间。 |
| 放松一下 | [LanternLoop](https://github.com/duyuuu2159/lanternloop) | 从一条线开始，解出闭环，逐关点亮地图。 |
| 排练讲稿 | [CueBreeze](https://github.com/duyuuu2159/cuebreeze) | 设定每段目标时长，排练后回看实际节奏。 |
| 核对两张表 | [SheetStitch](https://github.com/duyuuu2159/sheetstitch) | 找出 CSV 与 TSV 的不一致，追溯到原始记录。 |
| 制作印刷品 | [PrismPress](https://github.com/duyuuu2159/prismpress) | 把照片拆成两色或三色的印刷色版。 |
| 制作浮雕 | [ReliefMint](https://github.com/duyuuu2159/reliefmint) | 调整底厚和高度，导出可打印的 STL 或 OBJ。 |
| 剪一段音频 | [TrackLens](https://github.com/duyuuu2159/tracklens) | 试听切点，按音频帧拆分 WAV 并保留标记。 |
| 控制仓库体积 | [RepoMeter](https://github.com/duyuuu2159/repometer) | 查看暂存区的大文件，设置单文件和总大小预算。 |

[按六类用途浏览更多项目](PROJECTS.zh-CN.md) · [查看英文目录](PROJECTS.md)

## 项目原则

- **本地优先**：能在本机完成的工作不上传、不追踪。
- **可验证**：每个成熟项目都提供测试、示例和清晰的输入输出约定。
- **可携带**：优先提供单文件 HTML、便携 CLI 或无需后端的运行方式。
- **中文友好**：项目 README 和界面尽量提供简体中文入口。

## 本地检查

进入任意项目目录后，优先运行仓库声明的测试命令；没有构建步骤的项目可以直接打开示例或单文件产物。
