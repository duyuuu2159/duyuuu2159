# 质量与验证

这组项目坚持一个简单标准：先让问题得到解决，再追求惊艳；先让结果可信，再增加聪明功能。

## 可靠性概览

- **[FridgeFlow](https://github.com/duyuuu2159/fridgeflow)** — 离线优先的浏览器应用，包含 PWA 外壳与 Node.js 24/26 测试矩阵。
- **[EnvLedger](https://github.com/duyuuu2159/envledger)** — 为 CI、问题报告和漂移检查生成可复现的环境指纹。
- **[RepoMeter](https://github.com/duyuuu2159/repometer)** — 用确定性的 Git 快照报告追踪仓库体积预算。
- **[WeekWheel](https://github.com/duyuuu2159/weekwheel)** — 面向真实时区与夏令时边界，比较跨时区会议时段。

## 验证习惯

1. 样例尽量小、可读、可检查。
2. 相同输入应得到一致且有用的结果。
3. 优先采用本地数据和显式导出，避免隐藏服务。
4. 不只写成功路径，也说明失败时会发生什么。
5. 把 CI 当作产品的一部分：反馈快、日志清楚、依赖版本明确。

## 按需求开始

- 想离线整理食材、安排优先消耗顺序：试试 **FridgeFlow**。
- 想复现 CI 或机器上的环境差异：试试 **EnvLedger**。
- 想定位 Git 仓库体积增长：试试 **RepoMeter**。
- 想为跨时区团队安排会议：试试 **WeekWheel**。

各项目的具体许可、安装步骤和兼容范围，请以对应仓库中的 `LICENSE`、README 与 CI 配置为准。反馈问题时，附上最小复现步骤会更容易定位。
