# Bayesian Platform · 迁移演练

这是一份根据已有 SC 工作区生成的迁移预演。日期表示计划日期，提交使用创建当时的时间。P01–P30 是模拟 PR 编号，合并记录由程序生成，没有个人署名的评审或批准。正式项目仍在单独的私有仓库。

**查看方法**　点击分支查看当时的完整项目，点击“差异”查看本次改动，点击提交号查看某一步。你负责后端和正式合并，搭档负责前端。每项先从前一个版本开始，按顺序提交。评审意见和实际修复以正式开发为准，不需要按预演凑数。

第 1 天沿用 [初始提交 a1f6d64](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a1f6d64053c0e175f395cb5d990a281a644d39ea)。合并到 P11 可检查数据版本，P16 可查看训练参数，P22 可查看导出，P28 可查看评价，P30 是目标快照。

## 核对结果

- 30 个分支各有对应的合并提交，81 次增量提交均有文件变化。最终 184 个文件与本地目标快照逐字节一致，软著清单 80 项哈希已核对。
- 前端各分支末版通过 Vue 类型检查，最终 Vite 构建通过。后端检查了模块导入和 OpenAPI 路径生成，最终有 23 条路径。Java 构建使用本地提供的 JAR，仓库不含这些二进制文件。
- 下面的验收项是待执行的业务测试。没有连接真实数据库、训练任务或外部 AI 服务进行端到端验收。P13 展示的是显式标注的样例。训练入口对应 RiskAnalysis.vue，模型评价从 ModelCenter.vue 打开。
- 与原计划相比，提前引入了预览依赖、算法常量与模型评价字段，避免出现悬空导入。P29 只移除实际存在的过渡样式。正式执行时若无对应改动可跳过。

## 每日索引

| 计划日期 | 天数 | 顺序 | 开发提交 |
|---|---|---|---:|
| 2026-12-22 | 1 | 初始版本 | 1 |
| 2026-12-23 | 2 | [P01 local-db](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/4a3f0b719c51822be9ff786374f1c670921ddf39) → [P02 page-shell](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/711fbe853d8eef465cb39eb0a122020698507b0a) | 5 |
| 2026-12-24 | 3 | [P03 db-tables](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f24052cf1ad8f7acf206eb6d868ba0d04588350e) → [P04 request](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/7ed4612e2deb66c8b1b2502fbf664cde25adf3a2) | 6 |
| 2026-12-25 | 4 | [P05 read-data](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a0351292556606401f69c0679ba9fb344c973bc4) → [P06 preview-table](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6e24fce367405cf1d21d978302aad2d84f852556) | 4 |
| 2026-12-26 | 5 | [P07 data-upload](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/17554c9c33f4db62e698ea3cda60534311e49a4f) → [P08 data-list](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/689eca926f06649b5e14d2bb74ac88502837d757) | 6 |
| 2026-12-27 | 6 | [P09 data-detail](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8665fea5bd09a4b7a4a23e5992131d6eab28ea70) | 3 |
| 2026-12-28 | 7 | [P10 data-revision](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/bcf11dd4b3f16ba77c0062caf8bfe026aaae7998) → [P11 revision-view](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/9c6a6e9e2d85616cb5603d878ee9f5e1c6f44dbf) | 5 |
| 2026-12-29 | 8 | [P12 nb-service](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/75d8205783edae3e4af8776dba046260b1de0267) → [P13 model-list](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/d85b23c0b03d081cf85f085c3a6451622224d1ee) | 5 |
| 2026-12-30 | 9 | [P14 pmwnb](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8200d978a23da5f66bd04d3997bce67e18a6ad25) | 3 |
| 2026-12-31 | 10 | [P15 algorithms](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5c306dccd6699b9bac249a42ceee327894890083) → [P16 train-form](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5d9a450bca920e8b08382e7ba91f1037a4ad02c4) | 5 |
| 2027-01-01 | 11 | [P17 model-api](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/52a3f97d50e28029184d313397dc77e3a067e79d) | 3 |
| 2027-01-02 | 12 | [P18 train-queue](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fd0b7959ca28b3d57c382847ec9947966f6be7a8) → [P19 job-status](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1fd4cf7c55adbe9bb2bb918ce873f7b1f0654e9e) | 7 |
| 2027-01-03 | 13 | [P20 model-detail](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/db1185dc87167757919659a659ecfc37950a1d7f) | 3 |
| 2027-01-04 | 14 | [P21 model-export](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/3fc4b0d8783a90107b6554a8bc0ba9eccbfba605) → [P22 download](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/534cf541ea0f198409d0bcce12f294de993fa204) | 5 |
| 2027-01-05 | 15 | [P23 ai-settings](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6ebc0a2a63c7b637755375ea9212ca1ce69557c2) | 3 |
| 2027-01-06 | 16 | [P24 settings](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1f54a18cf35821ea01efc061e35a0bb510af2533) → [P25 stream](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/aab9912e66194f28d5aaa7e0531e6822533876fb) | 5 |
| 2027-01-07 | 17 | [P26 data-analysis](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/327652bb7864141ce6e70448693ee8cae9a78ec5) | 3 |
| 2027-01-08 | 18 | [P27 evaluation](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/604e88ea00261b07d7b76d461d35832ec63f98b9) → [P28 risk-view](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/9d563073b67082121cc5ad958b74b162cc24911b) | 6 |
| 2027-01-09 | 19 | [P29 ui-check](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/2d24648d7bd93a375600eb61ee00400cf279f3a2) | 1 |
| 2027-01-10 | 20 | [P30 run-local](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a8c2901529da8fe826f6a59bb87e50cae5e9be8f) | 3 |

## P01　本地配置与 PostgreSQL

2026-12-23　你 · 后端　[`local-db`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/4a3f0b719c51822be9ff786374f1c670921ddf39) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/a1f6d64053c0e175f395cb5d990a281a644d39ea...4a3f0b719c51822be9ff786374f1c670921ddf39) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7ea47562513889fdb6687bae7af3dc1883eb7363)

- [`de577a1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/de577a183580e3e977dcc1d915c90c45f34fe76f) 整理服务端口、存储路径及环境变量示例 · 5 个文件
- [`5e7ad84`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5e7ad847abd9dd2720fc49020d7dd78ea864c2f8) 加入本地 PostgreSQL 容器配置 · 1 个文件
- [`4a3f0b7`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/4a3f0b719c51822be9ff786374f1c670921ddf39) 提供 SQLAlchemy 会话和请求结束清理 · 3 个文件

待验收　空库能连接，缺配置有提示，健康检查仍可用。

## P02　页面入口和路由

2026-12-23　搭档 · 前端　[`page-shell`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/711fbe853d8eef465cb39eb0a122020698507b0a) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/7ea47562513889fdb6687bae7af3dc1883eb7363...711fbe853d8eef465cb39eb0a122020698507b0a) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/01c6727be375bd87519e25dec20876b33bdd2f36)

- [`a9b74a8`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/a9b74a87c3409a3581d7b00f072b5106bfc60791) 首页列出三个功能入口 · 2 个文件
- [`711fbe8`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/711fbe853d8eef465cb39eb0a122020698507b0a) 启用路由与 Pinia，标出尚未接入的页面 · 3 个文件

待验收　刷新三个路由不白屏，保留连接检测。

## P03　数据表和初始化

2026-12-24　你 · 后端　[`db-tables`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f24052cf1ad8f7acf206eb6d868ba0d04588350e) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/01c6727be375bd87519e25dec20876b33bdd2f36...f24052cf1ad8f7acf206eb6d868ba0d04588350e) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ce9fbfcf3bb44bc337964c11b8df61b09eb8c419)

- [`aaff051`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/aaff051d977ebaf89242c4b60c4da719314eb364) 加入数据集及修订记录映射 · 2 个文件
- [`ec7d718`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ec7d718db9715886834474bf71ce5101152f0fb9) 建立模型、算法、配置及闭环记录的关系 · 6 个文件
- [`808ea22`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/808ea22a35f8722ac6b84621164f23d3e1f7fa45) 统一请求模型、序列化和服务错误处理 · 12 个文件
- [`f24052c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f24052cf1ad8f7acf206eb6d868ba0d04588350e) 加入建表和算法种子数据入口 · 1 个文件

待验收　空库初始化两次不报错，启动不依赖未迁移的路由。

## P04　接口请求和错误处理

2026-12-24　搭档 · 前端　[`request`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/7ed4612e2deb66c8b1b2502fbf664cde25adf3a2) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/ce9fbfcf3bb44bc337964c11b8df61b09eb8c419...7ed4612e2deb66c8b1b2502fbf664cde25adf3a2) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b8dc649c66a857c14d9e5adbb32b95e5f4ae1a0e)

- [`47f7234`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/47f72343c768f9c3e1a9169959033c5322daf528) 建立请求实例和前端数据类型 · 2 个文件
- [`7ed4612`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7ed4612e2deb66c8b1b2502fbf664cde25adf3a2) 拆解接口响应并统一错误和流式解析 · 1 个文件

待验收　断网、超时、非 JSON 响应不留加载动画。

## P05　CSV 与 ARFF 文件读写

2026-12-25　你 · 后端　[`read-data`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a0351292556606401f69c0679ba9fb344c973bc4) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/b8dc649c66a857c14d9e5adbb32b95e5f4ae1a0e...a0351292556606401f69c0679ba9fb344c973bc4) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c713a965ada14ba38d27aeb990e6900b99627a4f)

- [`fddd440`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fddd4408b39e95bc90ffc14fb824358a8f48d9e7) 识别文件格式，读取 CSV 并统计行数 · 1 个文件
- [`5093d13`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5093d13cade3b752826992c82fb14ff31792afbe) 解析 ARFF 属性、引号和空列 · 1 个文件
- [`a035129`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/a0351292556606401f69c0679ba9fb344c973bc4) 统一文件读写与 ARFF 转义 · 2 个文件

待验收　逗号、缺失值和中文列名读写正确。

## P06　分页预览组件

2026-12-25　搭档 · 前端　[`preview-table`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6e24fce367405cf1d21d978302aad2d84f852556) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/c713a965ada14ba38d27aeb990e6900b99627a4f...6e24fce367405cf1d21d978302aad2d84f852556) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fde355d0579d69ee191bf821963f16afa4a0e798)

- [`6e24fce`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6e24fce367405cf1d21d978302aad2d84f852556) 加入预览表、字段映射及滚动辅助函数 · 6 个文件

待验收　用本地样例验证空表、长列名和 0 值。

## P07　数据集上传与读取

2026-12-26　你 · 后端　[`data-upload`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/17554c9c33f4db62e698ea3cda60534311e49a4f) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/fde355d0579d69ee191bf821963f16afa4a0e798...17554c9c33f4db62e698ea3cda60534311e49a4f) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fb1de59e35cf2847c31e2e28ff6102e72c062cfc)

- [`494396c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/494396c5b7d2cf2f90888ed968dfe4a7050f576d) 限制上传路径并处理文件落盘 · 1 个文件
- [`3c0eebf`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3c0eebf8f28e70bfcfa78060e06141984853f6bb) 建立版本展示规则和字段映射 · 2 个文件
- [`c551ec5`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c551ec5b4c1ac2763809f72931d24ea0cae9761b) 接通数据集上传、列表和详情 · 5 个文件
- [`17554c9`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/17554c9c33f4db62e698ea3cda60534311e49a4f) 开放字段和预览查询 · 1 个文件

待验收　上传小样本后重启仍能查到，坏文件不留记录。

## P08　数据集列表及上传

2026-12-26　搭档 · 前端　[`data-list`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/689eca926f06649b5e14d2bb74ac88502837d757) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/fb1de59e35cf2847c31e2e28ff6102e72c062cfc...689eca926f06649b5e14d2bb74ac88502837d757) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/4c24000afe2a891240e290364ea23fedeee19a86)

- [`e06af20`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e06af20a86cd50437d324c39f33fe11fac35407b) 列表接入查询，处理空结果和请求失败 · 2 个文件
- [`689eca9`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/689eca926f06649b5e14d2bb74ac88502837d757) 上传 CSV 或 ARFF 后刷新列表 · 1 个文件

待验收　真实上传后列表刷新，接口失败可重试。

## P09　数据集详情和预览

2026-12-27　搭档 · 前端　[`data-detail`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8665fea5bd09a4b7a4a23e5992131d6eab28ea70) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/4c24000afe2a891240e290364ea23fedeee19a86...8665fea5bd09a4b7a4a23e5992131d6eab28ea70) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/4c70e936279f959683f71e6da6813f15f3ce6a4b)

- [`2fddd6b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/2fddd6b07cf388720125899158fb27553136dca4) 从列表进入字段详情 · 2 个文件
- [`226d9f6`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/226d9f6df4bf31a2a58fbae210f4d87695480502) 接入分页预览和标签列展示 · 1 个文件
- [`8665fea`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8665fea5bd09a4b7a4a23e5992131d6eab28ea70) 返回列表时恢复滚动位置 · 1 个文件

待验收　从列表进入再返回，切换数据集不串行。

## P10　数据追加和版本保护

2026-12-28　你 · 后端　[`data-revision`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/bcf11dd4b3f16ba77c0062caf8bfe026aaae7998) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/4c70e936279f959683f71e6da6813f15f3ce6a4b...bcf11dd4b3f16ba77c0062caf8bfe026aaae7998) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7f8c6d739aab03d6fb98051c5bc62f2696cd2912)

- [`f4100d0`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f4100d0e0bf3b3d8fcded727a119da7f1d19c731) 引入版本数据约束和字段转换 · 2 个文件
- [`8d0a27e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8d0a27e5bb2ecbfa330156fd29fd288bb0632d17) 开放追加和历史修订查询 · 1 个文件
- [`bcf11dd`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/bcf11dd4b3f16ba77c0062caf8bfe026aaae7998) 加入禁用与删除接口并检查引用 · 1 个文件

待验收　列不匹配拒绝追加，旧版本仍可查。

## P11　版本管理界面

2026-12-28　搭档 · 前端　[`revision-view`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/9c6a6e9e2d85616cb5603d878ee9f5e1c6f44dbf) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/7f8c6d739aab03d6fb98051c5bc62f2696cd2912...9c6a6e9e2d85616cb5603d878ee9f5e1c6f44dbf) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/85f1919b6602028e27ec8140f73eb8a87051578c)

- [`08fc352`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/08fc3524b414b8d24c50efcf220a15d19dad97d6) 接通版本弹窗、禁用和删除入口 · 1 个文件
- [`9c6a6e9`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9c6a6e9e2d85616cb5603d878ee9f5e1c6f44dbf) 允许追加数据并刷新版本 · 1 个文件

待验收　追加失败保留原版本，禁用后列表同步。

## P12　接入算法组 NB 服务

2026-12-29　你 · 后端　[`nb-service`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/75d8205783edae3e4af8776dba046260b1de0267) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/85f1919b6602028e27ec8140f73eb8a87051578c...75d8205783edae3e4af8776dba046260b1de0267) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/08cc9d3f13c1c6243f98bfee1570402f87028940)

- [`f743d62`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f743d6278906f9ed644c64f34e0404a8781d74a4) 保留算法组来源及 NB 源码 · 50 个文件
- [`827ab82`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/827ab825b0b3f294085b3fb02101cdd44b0f5a39) 引入兼容类和通用服务封装 · 12 个文件
- [`75d8205`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/75d8205783edae3e4af8776dba046260b1de0267) 接入 NB 构建脚本和 Java 服务入口 · 2 个文件

待验收　备齐外部依赖后编译并访问 NB 健康接口。

## P13　模型列表和状态筛选

2026-12-29　搭档 · 前端　[`model-list`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/d85b23c0b03d081cf85f085c3a6451622224d1ee) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/08cc9d3f13c1c6243f98bfee1570402f87028940...d85b23c0b03d081cf85f085c3a6451622224d1ee) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/55352f717e60089c408447c7d2c6c5078c3e641f)

- [`1f696ae`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1f696ae67a675bd4136f2827d4c016b757cb6a34) 使用明确标注的样例预览模型状态 · 3 个文件
- [`d85b23c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/d85b23c0b03d081cf85f085c3a6451622224d1ee) 按状态过滤模型 · 1 个文件

待验收　空列表、训练中、失败三种状态可区分。

## P14　PMWNB 与联合构建

2026-12-30　你 · 后端　[`pmwnb`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8200d978a23da5f66bd04d3997bce67e18a6ad25) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/55352f717e60089c408447c7d2c6c5078c3e641f...8200d978a23da5f66bd04d3997bce67e18a6ad25) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7345f164439b6d8009b19c2ad02c6772b4dabbb7)

- [`b937fd1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b937fd136febbb13de5f2b75718d3eb657fec64d) 同步算法组提供的 PMWNB 源码 · 21 个文件
- [`fc74595`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fc74595576d10c453c40b03af95613ff91bc9530) 编译服务封装并校验基础 JAR · 2 个文件
- [`8200d97`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8200d978a23da5f66bd04d3997bce67e18a6ad25) 统一两套算法的构建入口 · 1 个文件

待验收　核实基础 JAR 和外部库，两个服务均可访问，缺包时明确报错。

## P15　算法目录和健康检测

2026-12-31　你 · 后端　[`algorithms`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5c306dccd6699b9bac249a42ceee327894890083) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/7345f164439b6d8009b19c2ad02c6772b4dabbb7...5c306dccd6699b9bac249a42ceee327894890083) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fa1b83affc7f8368a6ce1cf69a23e979bb407939)

- [`0b8d7e9`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0b8d7e9580c52989dca00e4b880d3b64b05ab858) 根据算法编码解析服务地址 · 1 个文件
- [`012f5d7`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/012f5d74a47901308c5c2b7c5a1f75ddff1ea980) 接入算法列表和状态过滤 · 3 个文件
- [`5c306dc`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5c306dccd6699b9bac249a42ceee327894890083) 报告数据库和 Java 服务状态 · 1 个文件

待验收　服务离线可辨识，列表不返回重复编码。

## P16　训练参数选择

2026-12-31　搭档 · 前端　[`train-form`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5d9a450bca920e8b08382e7ba91f1037a4ad02c4) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/fa1b83affc7f8368a6ce1cf69a23e979bb407939...5d9a450bca920e8b08382e7ba91f1037a4ad02c4) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3dcba6f75de891f870031859b83bb1481f25feab)

- [`5af9c3b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5af9c3b8d18961d29bbfcf5a1aca8d105bdcc39b) 在训练页选择数据版本和算法 · 3 个文件
- [`5d9a450`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5d9a450bca920e8b08382e7ba91f1037a4ad02c4) 根据算法显示参数结构并在切换时重置输入 · 1 个文件

待验收　切换算法后清除不适用参数，未接通前不允许提交。

## P17　模型查询和同步训练

2027-01-01　你 · 后端　[`model-api`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/52a3f97d50e28029184d313397dc77e3a067e79d) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/3dcba6f75de891f870031859b83bb1481f25feab...52a3f97d50e28029184d313397dc77e3a067e79d) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/adb83e6c094539cd2ae4d3462305fae98e607a35)

- [`be768d8`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/be768d892dbd571aa1c0bb457e91468eb930457f) 返回模型列表、版本详情和评价属性 · 5 个文件
- [`a65b702`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/a65b7028083b1e150024cc62731d63e2fdf37d54) 封装算法训练调用和模型路径 · 1 个文件
- [`52a3f97`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/52a3f97d50e28029184d313397dc77e3a067e79d) 开放同步训练并保存执行结果 · 1 个文件

待验收　小样本训练完成后能从详情读到版本和指标。

## P18　异步任务队列

2027-01-02　你 · 后端　[`train-queue`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fd0b7959ca28b3d57c382847ec9947966f6be7a8) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/adb83e6c094539cd2ae4d3462305fae98e607a35...fd0b7959ca28b3d57c382847ec9947966f6be7a8) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/2020fcd5c54c4e75a8ea353302aed1659d6beb5a)

- [`0229b2e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0229b2e0a97f3024fbc01b2498d19f715e4d4cca) 建立任务队列和待执行编号集合 · 1 个文件
- [`8280236`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/828023624db46fdb60f7fb05fc465139f5e072aa) 随服务启停后台工作线程 · 2 个文件
- [`f307e05`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f307e05ecc0caa54d8727711d3889b983cce9979) 定期回收中断和过期任务 · 1 个文件
- [`fd0b795`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fd0b7959ca28b3d57c382847ec9947966f6be7a8) 开放异步训练入口并使用队列去重 · 1 个文件

待验收　任务有明确终态，重复入队和服务重启可验证。

## P19　训练提交和状态跟踪

2027-01-02　搭档 · 前端　[`job-status`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1fd4cf7c55adbe9bb2bb918ce873f7b1f0654e9e) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/2020fcd5c54c4e75a8ea353302aed1659d6beb5a...1fd4cf7c55adbe9bb2bb918ce873f7b1f0654e9e) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/03a9eebff42aa51d5252736bd3a83ef5df1cf04e)

- [`b0ce23d`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b0ce23db7adc54101c8ba5492a8a17460e5a75e3) 提交训练任务并显示返回编号 · 1 个文件
- [`027acfd`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/027acfd097c3ac38713389041a97d7f6b77fa41b) 让 Pinia 管理后台任务与轮询 · 4 个文件
- [`1fd4cf7`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1fd4cf7c55adbe9bb2bb918ce873f7b1f0654e9e) 切换为带参数校验和任务跟踪的训练页面 · 1 个文件

待验收　提交一次只产生一个任务，切页停止旧轮询。

## P20　模型详情与删除

2027-01-03　搭档 · 前端　[`model-detail`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/db1185dc87167757919659a659ecfc37950a1d7f) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/03a9eebff42aa51d5252736bd3a83ef5df1cf04e...db1185dc87167757919659a659ecfc37950a1d7f) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/62b67c8db901b87ed1a6f307e49bc46d08df06fc)

- [`71f5dce`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/71f5dce627233f01755fded4c941dd486a1fe733) 替换列表样例，显示真实模型及其指标 · 1 个文件
- [`7940531`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7940531a51e8917fc72e35901d60d394bf3d0f72) 删除前确认，失败保留原列表 · 1 个文件
- [`db1185d`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/db1185dc87167757919659a659ecfc37950a1d7f) 接入模型卡片、分页和比较，暂时关闭导出与评价入口 · 2 个文件

待验收　刷新后列表与数据库一致，删除失败还原界面。

## P21　模型包导出

2027-01-04　你 · 后端　[`model-export`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/3fc4b0d8783a90107b6554a8bc0ba9eccbfba605) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/62b67c8db901b87ed1a6f307e49bc46d08df06fc...3fc4b0d8783a90107b6554a8bc0ba9eccbfba605) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1751d48004b3137f6f31eaf3ebe722b4351dfca5)

- [`1044b70`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1044b7026289661855e32e3956b54019902b2246) 按模型和数据版本构造导出包 · 1 个文件
- [`cadc829`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/cadc829df04446cda8eecd7e303f8d30810a44d3) 开放单个模型包生成和下载 · 1 个文件
- [`3fc4b0d`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3fc4b0d8783a90107b6554a8bc0ba9eccbfba605) 接入多模型归档与错误响应 · 1 个文件

待验收　校验包内容，缺失模型返回明确错误。

## P22　前端下载

2027-01-04　搭档 · 前端　[`download`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/534cf541ea0f198409d0bcce12f294de993fa204) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/1751d48004b3137f6f31eaf3ebe722b4351dfca5...534cf541ea0f198409d0bcce12f294de993fa204) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ac11bac26de4fbfe0f216bc8d43abef81f451412)

- [`c31c467`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c31c4671ec571790a9060dbca185a01850f93bc9) 启用单模型导出按钮 · 1 个文件
- [`534cf54`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/534cf541ea0f198409d0bcce12f294de993fa204) 启用多选和批量打包下载 · 1 个文件

待验收　文件可打开，错误响应不会被保存成压缩包。

## P23　AI 配置和连通测试

2027-01-05　你 · 后端　[`ai-settings`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6ebc0a2a63c7b637755375ea9212ca1ce69557c2) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/ac11bac26de4fbfe0f216bc8d43abef81f451412...6ebc0a2a63c7b637755375ea9212ca1ce69557c2) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/dde3ba92df145f9ba13131334a9ed70877e73ba0)

- [`e166163`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e1661631e1031c31dfd011cdde52ef37a498b06a) 引入配置服务与密钥读写逻辑 · 1 个文件
- [`130ad94`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/130ad9418406c11ddca333a84d8604500ee1d5e1) 开放读取和保存接口，仅返回脱敏密钥 · 2 个文件
- [`6ebc0a2`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6ebc0a2a63c7b637755375ea9212ca1ce69557c2) 接入上游连接测试 · 1 个文件

待验收　使用测试密钥，日志和响应不出现明文。

## P24　设置弹窗

2027-01-06　搭档 · 前端　[`settings`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1f54a18cf35821ea01efc061e35a0bb510af2533) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/dde3ba92df145f9ba13131334a9ed70877e73ba0...1f54a18cf35821ea01efc061e35a0bb510af2533) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/36f76429ac6e7375f7d7802598e9a8bdad24849f)

- [`868bdda`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/868bdda99457f361759a672185f522a005a814c1) 提供设置查询、更新与测试请求 · 1 个文件
- [`1f54a18`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1f54a18cf35821ea01efc061e35a0bb510af2533) 从顶部导航打开配置对话框 · 2 个文件

待验收　关闭重开不会回显完整密钥，失败可重试。

## P25　数据集分析接口

2027-01-06　你 · 后端　[`stream`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/aab9912e66194f28d5aaa7e0531e6822533876fb) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/36f76429ac6e7375f7d7802598e9a8bdad24849f...aab9912e66194f28d5aaa7e0531e6822533876fb) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/86b6e525d6aa8ac30833f9e4a16f6e178a8fe348)

- [`5c75acd`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5c75acd71462a8ea0f6ca125f63eacde0c789851) 统一 SSE 事件和流响应格式 · 1 个文件
- [`f462481`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f462481eaed262e5119d8b86063cf2118791fe0e) 接入分析缓存和不可用时的回退结果 · 3 个文件
- [`aab9912`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/aab9912e66194f28d5aaa7e0531e6822533876fb) 开放分析事件流 · 1 个文件

待验收　用模拟服务验证首包、结束和异常三个事件。

## P26　数据集分析弹窗

2027-01-07　搭档 · 前端　[`data-analysis`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/327652bb7864141ce6e70448693ee8cae9a78ec5) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/86b6e525d6aa8ac30833f9e4a16f6e178a8fe348...327652bb7864141ce6e70448693ee8cae9a78ec5) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9e0ca45a887039519e4f0f00a8cab215db6b828c)

- [`3a97c2e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3a97c2e8780a28e5f2687598110998c3c8194846) 显示流式结果和分析状态，先用纯文本 · 1 个文件
- [`396dfae`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/396dfae486712c9280c45ac72e7f92354064a4d7) 离开页面时统一取消请求并清理对话框状态 · 1 个文件
- [`327652b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/327652bb7864141ce6e70448693ee8cae9a78ec5) 渲染经过净化的 Markdown 内容 · 1 个文件

待验收　切换数据集后旧请求不再写入，输出安全渲染。

## P27　模型评价

2027-01-08　你 · 后端　[`evaluation`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/604e88ea00261b07d7b76d461d35832ec63f98b9) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/9e0ca45a887039519e4f0f00a8cab215db6b828c...604e88ea00261b07d7b76d461d35832ec63f98b9) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/90905b20869befdc4d9622f9c32ccc0f5bb395ca)

- [`cc01c6a`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/cc01c6a70ea89b238eb590c0b6cb5b000429ca22) 接入模型评价上下文及规则回退 · 1 个文件
- [`af2cb39`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/af2cb39edc25c02afd25f20411c5a4649412a41b) 返回已有评价并检查指标是否仍有效 · 2 个文件
- [`604e88e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/604e88ea00261b07d7b76d461d35832ec63f98b9) 支持流式生成评价 · 1 个文件

待验收　无模型、无指标和正常评价三条路径均验证。

## P28　联通模型评价与训练页面

2027-01-08　搭档 · 前端　[`risk-view`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/9d563073b67082121cc5ad958b74b162cc24911b) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/90905b20869befdc4d9622f9c32ccc0f5bb395ca...9d563073b67082121cc5ad958b74b162cc24911b) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c3b3ffc54a09304cf40ae0fd56c0dc1a36b0c3b1)

- [`7187b69`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7187b69cf84328e57872ec0b4cbe66770cc0437b) 开放模型评价入口和结果查看 · 1 个文件
- [`c222b9c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c222b9c9210b6a42c1ed42192e6644374882c350) 启用评价报告导出 · 1 个文件
- [`9d56307`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9d563073b67082121cc5ad958b74b162cc24911b) 恢复路由切换时的页面标题 · 1 个文件

待验收　从模型进入评价，切换模型不会残留上次内容。

## P29　前端收尾

2027-01-09　搭档 · 前端　[`ui-check`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/2d24648d7bd93a375600eb61ee00400cf279f3a2) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/c3b3ffc54a09304cf40ae0fd56c0dc1a36b0c3b1...2d24648d7bd93a375600eb61ee00400cf279f3a2) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/be935763e1782f913b1a89c192d26ed1c6941ca6)

- [`2d24648`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/2d24648d7bd93a375600eb61ee00400cf279f3a2) 移除过渡导航样式，保留正式页面布局 · 1 个文件

待验收　全新安装后构建通过，上传到评价的页面流程走通。

## P30　本地启动与版本核对

2027-01-10　你 · 后端　[`run-local`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a8c2901529da8fe826f6a59bb87e50cae5e9be8f) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/be935763e1782f913b1a89c192d26ed1c6941ca6...a8c2901529da8fe826f6a59bb87e50cae5e9be8f) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9fe339f8117a8f2610f0cef9f234affe9cbc7a00)

- [`9b66387`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9b66387dde88357ab4397c10eaf5fcf78c693bb9) 接入正式应用入口、路由和静态资源回退 · 1 个文件
- [`0202f64`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0202f640e839c0faaf64249747e00e7b24f4a1b9) 整合 Windows 启动、停止与端口检查 · 2 个文件
- [`a8c2901`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/a8c2901529da8fe826f6a59bb87e50cae5e9be8f) 说明迁移来源和运行依赖，排除临时目录 · 1 个文件

待验收　冷启动、训练、导出、评价、停止均实测，80 项哈希逐条核对。
