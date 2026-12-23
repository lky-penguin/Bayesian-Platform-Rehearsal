# Bayesian Platform · 迁移演练

这是一份根据已有 SC 工作区生成的迁移预演。日期表示计划日期，提交使用创建当时的时间。P01–P30 是模拟 PR 编号，合并记录由程序生成，没有个人署名的评审或批准。正式项目仍在单独的私有仓库。

**查看方法**　点击分支查看当时的完整项目，点击“差异”查看本次改动，点击提交号查看某一步。你负责后端和正式合并，搭档负责前端。每项先从前一个版本开始，按顺序提交。评审意见和实际修复以正式开发为准，不需要按预演凑数。

第 1 天沿用 [初始提交 a1f6d64](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/a1f6d64053c0e175f395cb5d990a281a644d39ea)。合并到 P11 可检查数据版本，P16 可查看训练参数，P22 可查看导出，P28 可查看评价，P30 是目标快照。

## 提交约定

后续开发提交和合并提交仅写一行标题，正文留空。变更说明和验收项写在 PR 或本手册中。演练记录只用于规划与复核。

## 核对结果

- 30 个分支各有对应的合并提交，81 次增量提交均有文件变化。最终 184 个文件与本地目标快照逐字节一致，软著清单 80 项哈希已核对。
- 前端各分支末版通过 Vue 类型检查，最终 Vite 构建通过。后端检查了模块导入和 OpenAPI 路径生成，最终有 23 条路径。Java 构建使用本地提供的 JAR，仓库不含这些二进制文件。
- 下面的验收项是待执行的业务测试。没有连接真实数据库、训练任务或外部 AI 服务进行端到端验收。P13 展示的是显式标注的样例。训练入口对应 RiskAnalysis.vue，模型评价从 ModelCenter.vue 打开。
- 与原计划相比，提前引入了预览依赖、算法常量与模型评价字段，避免出现悬空导入。P29 只移除实际存在的过渡样式。正式执行时若无对应改动可跳过。

## 每日索引

| 计划日期 | 天数 | 顺序 | 开发提交 |
|---|---|---|---:|
| 2026-12-22 | 1 | 初始版本 | 1 |
| 2026-12-23 | 2 | [P01 local-db](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/41bd7925c3cbc9ec1cd348d12c5257933cead2e9) → [P02 page-shell](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/0a3055e8cff8b66dd4f14bd14e9bfcce45ee68b1) | 5 |
| 2026-12-24 | 3 | [P03 db-tables](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fd517f63999e80e87a616f54a2f0baf160c1fde7) → [P04 request](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/e1fb76f9a935b26d50654a6fa08731113aeaa867) | 6 |
| 2026-12-25 | 4 | [P05 read-data](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/800b4343c1a8c0035855a41dbe15f9a2084c7536) → [P06 preview-table](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/15b8a16cb095b0c6a306eb6ef71d12d8e2c402e4) | 4 |
| 2026-12-26 | 5 | [P07 data-upload](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f212198eac126ba28611301e9201b547d83efb80) → [P08 data-list](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/94e5303a23f1773b7e3c1beee01f08a111656705) | 6 |
| 2026-12-27 | 6 | [P09 data-detail](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/0a5ed7b11a0712eb84927d51ae2ba40b441fe4c8) | 3 |
| 2026-12-28 | 7 | [P10 data-revision](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/323ff33a0e4758cc43a41d7af8ba825a1011bdf6) → [P11 revision-view](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6904e0389e00faac778a7b704710e06aea64b6ac) | 5 |
| 2026-12-29 | 8 | [P12 nb-service](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/57b8e393050f193eeab96bdc487fb23c9979fdfe) → [P13 model-list](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/bb9d3792e39b296c3e6a12939a7abd9a05a3f159) | 5 |
| 2026-12-30 | 9 | [P14 pmwnb](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/13a5e37decefa992d273f7d8c0e28889bdfcdac0) | 3 |
| 2026-12-31 | 10 | [P15 algorithms](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/344324695f73976a3cdb02e3c54f549d3630087b) → [P16 train-form](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/b17e4602ca400c0d63ff6be6807b158526a46c06) | 5 |
| 2027-01-01 | 11 | [P17 model-api](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fbacaf7b5ede0848bbc840df43a43409137a3128) | 3 |
| 2027-01-02 | 12 | [P18 train-queue](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/927fee0c3b54e79edfd45f3655cd7f1e989775fa) → [P19 job-status](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1b7351779448a61dd04b89197f9dc30134a8df03) | 7 |
| 2027-01-03 | 13 | [P20 model-detail](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/de52a9a89a0b49efaee0dd989081df1265f1f6d4) | 3 |
| 2027-01-04 | 14 | [P21 model-export](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/c5639eb8677940304b519a74c6ea4698370145d9) → [P22 download](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6963128185768cfd79b60e5821734fe16759a678) | 5 |
| 2027-01-05 | 15 | [P23 ai-settings](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/b0f2f47093d07532b980ba31af51f43eeb701f28) | 3 |
| 2027-01-06 | 16 | [P24 settings](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5c98735f5965ea76c15bb26fb0ee7c96e6c27654) → [P25 stream](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/11a43e4440aa734f7d065e0d4195794d1d76d168) | 5 |
| 2027-01-07 | 17 | [P26 data-analysis](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f65ee985b7171098cc940cb01d6ab80528f79a03) | 3 |
| 2027-01-08 | 18 | [P27 evaluation](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8c12a3735c4b055fa960aeaee18f4ae578633f7e) → [P28 risk-view](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/265eef1ac912a2b8c444a06f7d5d2463211e678c) | 6 |
| 2027-01-09 | 19 | [P29 ui-check](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1716ab1fa71430a26a82d0f81e1f442bfebd4644) | 1 |
| 2027-01-10 | 20 | [P30 run-local](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/3369d22854258f0b6edf127c05e7592ab4892652) | 3 |

## P01　本地配置与 PostgreSQL

2026-12-23　你 · 后端　[`local-db`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/41bd7925c3cbc9ec1cd348d12c5257933cead2e9) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/a1f6d64053c0e175f395cb5d990a281a644d39ea...41bd7925c3cbc9ec1cd348d12c5257933cead2e9) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6731f2f00d2f6d2982da5ce5c4409d2fff143f2c)

- [`8b4b1ef`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8b4b1ef5ace2744792dc37341ea5d56d084bc6fe) 整理服务端口、存储路径及环境变量示例 · 5 个文件
- [`25be9f4`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/25be9f4a66bbf2bd4d1337fb37d0988d0c748e2c) 加入本地 PostgreSQL 容器配置 · 1 个文件
- [`41bd792`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/41bd7925c3cbc9ec1cd348d12c5257933cead2e9) 提供 SQLAlchemy 会话和请求结束清理 · 3 个文件

待验收　空库能连接，缺配置有提示，健康检查仍可用。

## P02　页面入口和路由

2026-12-23　搭档 · 前端　[`page-shell`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/0a3055e8cff8b66dd4f14bd14e9bfcce45ee68b1) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/6731f2f00d2f6d2982da5ce5c4409d2fff143f2c...0a3055e8cff8b66dd4f14bd14e9bfcce45ee68b1) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9c1cc2466d3930f0ac771b2234234ceb39a27b4d)

- [`36f1932`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/36f193215a95d449668f547d29bce5f73ae9d8f9) 首页列出三个功能入口 · 2 个文件
- [`0a3055e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0a3055e8cff8b66dd4f14bd14e9bfcce45ee68b1) 启用路由与 Pinia，标出尚未接入的页面 · 3 个文件

待验收　刷新三个路由不白屏，保留连接检测。

## P03　数据表和初始化

2026-12-24　你 · 后端　[`db-tables`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fd517f63999e80e87a616f54a2f0baf160c1fde7) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/9c1cc2466d3930f0ac771b2234234ceb39a27b4d...fd517f63999e80e87a616f54a2f0baf160c1fde7) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ffddacfd2a7403e9669857ec879072b3fd8308d0)

- [`6b6f26b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6b6f26b0a76bcc9163cdf16465cac11f6ba6f73b) 加入数据集及修订记录映射 · 2 个文件
- [`256678d`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/256678d833917701ff7411eeb980f6d5d0e7e179) 建立模型、算法、配置及闭环记录的关系 · 6 个文件
- [`f52a244`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f52a244a1aa810f828e85ed88e49a48e0286de05) 统一请求模型、序列化和服务错误处理 · 12 个文件
- [`fd517f6`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fd517f63999e80e87a616f54a2f0baf160c1fde7) 加入建表和算法种子数据入口 · 1 个文件

待验收　空库初始化两次不报错，启动不依赖未迁移的路由。

## P04　接口请求和错误处理

2026-12-24　搭档 · 前端　[`request`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/e1fb76f9a935b26d50654a6fa08731113aeaa867) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/ffddacfd2a7403e9669857ec879072b3fd8308d0...e1fb76f9a935b26d50654a6fa08731113aeaa867) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/781bfdaee5890500b32f7069742ea14b30b9aac9)

- [`7ebdeb4`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7ebdeb4d06a6a24e9c2138f2bdb9cb00ac62d4c2) 建立请求实例和前端数据类型 · 2 个文件
- [`e1fb76f`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e1fb76f9a935b26d50654a6fa08731113aeaa867) 拆解接口响应并统一错误和流式解析 · 1 个文件

待验收　断网、超时、非 JSON 响应不留加载动画。

## P05　CSV 与 ARFF 文件读写

2026-12-25　你 · 后端　[`read-data`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/800b4343c1a8c0035855a41dbe15f9a2084c7536) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/781bfdaee5890500b32f7069742ea14b30b9aac9...800b4343c1a8c0035855a41dbe15f9a2084c7536) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/dc36bb972f0490b0198d2f26aef468d970879671)

- [`085d445`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/085d4458fa3f29ce90ede022fc49f831e4fc44f0) 识别文件格式，读取 CSV 并统计行数 · 1 个文件
- [`0964a23`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0964a23bb2a43cd690b0073895df6492eed86e31) 解析 ARFF 属性、引号和空列 · 1 个文件
- [`800b434`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/800b4343c1a8c0035855a41dbe15f9a2084c7536) 统一文件读写与 ARFF 转义 · 2 个文件

待验收　逗号、缺失值和中文列名读写正确。

## P06　分页预览组件

2026-12-25　搭档 · 前端　[`preview-table`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/15b8a16cb095b0c6a306eb6ef71d12d8e2c402e4) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/dc36bb972f0490b0198d2f26aef468d970879671...15b8a16cb095b0c6a306eb6ef71d12d8e2c402e4) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/364963f8e68ac741dc401c738983e1bdea95974e)

- [`15b8a16`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/15b8a16cb095b0c6a306eb6ef71d12d8e2c402e4) 加入预览表、字段映射及滚动辅助函数 · 6 个文件

待验收　用本地样例验证空表、长列名和 0 值。

## P07　数据集上传与读取

2026-12-26　你 · 后端　[`data-upload`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f212198eac126ba28611301e9201b547d83efb80) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/364963f8e68ac741dc401c738983e1bdea95974e...f212198eac126ba28611301e9201b547d83efb80) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3b0dfc6f2648673ee2ef6c286e9710d21ef64245)

- [`2280286`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/22802868adc2c92c8ee762edd862b6fee8673e0e) 限制上传路径并处理文件落盘 · 1 个文件
- [`585cd11`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/585cd11584c2d2f1381c37d95d042c92cfa6d0e3) 建立版本展示规则和字段映射 · 2 个文件
- [`e3cb4b4`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e3cb4b48bdc7cf3bd5af68bfe022e37468acae4d) 接通数据集上传、列表和详情 · 5 个文件
- [`f212198`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f212198eac126ba28611301e9201b547d83efb80) 开放字段和预览查询 · 1 个文件

待验收　上传小样本后重启仍能查到，坏文件不留记录。

## P08　数据集列表及上传

2026-12-26　搭档 · 前端　[`data-list`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/94e5303a23f1773b7e3c1beee01f08a111656705) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/3b0dfc6f2648673ee2ef6c286e9710d21ef64245...94e5303a23f1773b7e3c1beee01f08a111656705) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5599f094c0727f0e2be517cf87ea9ab59a46aadd)

- [`7f958f5`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7f958f5d0b94d325c6fe2cb98a3233fdb557f391) 列表接入查询，处理空结果和请求失败 · 2 个文件
- [`94e5303`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/94e5303a23f1773b7e3c1beee01f08a111656705) 上传 CSV 或 ARFF 后刷新列表 · 1 个文件

待验收　真实上传后列表刷新，接口失败可重试。

## P09　数据集详情和预览

2026-12-27　搭档 · 前端　[`data-detail`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/0a5ed7b11a0712eb84927d51ae2ba40b441fe4c8) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/5599f094c0727f0e2be517cf87ea9ab59a46aadd...0a5ed7b11a0712eb84927d51ae2ba40b441fe4c8) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/d39ba9565d45021265f94364ec270081ce4112a1)

- [`e5aef3c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e5aef3c1f0fc5ef0122d9e79d7e0dd0d65e741a8) 从列表进入字段详情 · 2 个文件
- [`d6f9663`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/d6f9663659c7730bf25df968203499c4484f47d0) 接入分页预览和标签列展示 · 1 个文件
- [`0a5ed7b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0a5ed7b11a0712eb84927d51ae2ba40b441fe4c8) 返回列表时恢复滚动位置 · 1 个文件

待验收　从列表进入再返回，切换数据集不串行。

## P10　数据追加和版本保护

2026-12-28　你 · 后端　[`data-revision`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/323ff33a0e4758cc43a41d7af8ba825a1011bdf6) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/d39ba9565d45021265f94364ec270081ce4112a1...323ff33a0e4758cc43a41d7af8ba825a1011bdf6) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/45ca21eb30ad2f624c3530fa5c1ecf329e9d4eb4)

- [`27c381b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/27c381b0d435306774c8465457279dd89642e3c7) 引入版本数据约束和字段转换 · 2 个文件
- [`7665221`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/76652216fe2f4a1300642660ed96a4bbc24cec96) 开放追加和历史修订查询 · 1 个文件
- [`323ff33`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/323ff33a0e4758cc43a41d7af8ba825a1011bdf6) 加入禁用与删除接口并检查引用 · 1 个文件

待验收　列不匹配拒绝追加，旧版本仍可查。

## P11　版本管理界面

2026-12-28　搭档 · 前端　[`revision-view`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6904e0389e00faac778a7b704710e06aea64b6ac) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/45ca21eb30ad2f624c3530fa5c1ecf329e9d4eb4...6904e0389e00faac778a7b704710e06aea64b6ac) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/d15d5e49ca69d79f59448469be8cf6b7937e0eda)

- [`e52c7bc`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e52c7bc8bced8e95dbdaf0756a10a7317d505bbc) 接通版本弹窗、禁用和删除入口 · 1 个文件
- [`6904e03`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6904e0389e00faac778a7b704710e06aea64b6ac) 允许追加数据并刷新版本 · 1 个文件

待验收　追加失败保留原版本，禁用后列表同步。

## P12　接入算法组 NB 服务

2026-12-29　你 · 后端　[`nb-service`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/57b8e393050f193eeab96bdc487fb23c9979fdfe) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/d15d5e49ca69d79f59448469be8cf6b7937e0eda...57b8e393050f193eeab96bdc487fb23c9979fdfe) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5d8599d2e7e6c0e2abf2799e021b0324c305ee9c)

- [`bb85360`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/bb853600222355e57ad42b8f65cab7578e1199d3) 保留算法组来源及 NB 源码 · 50 个文件
- [`1f05d64`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1f05d647a2a1bd752320b211e5138d89fc1d27c1) 引入兼容类和通用服务封装 · 12 个文件
- [`57b8e39`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/57b8e393050f193eeab96bdc487fb23c9979fdfe) 接入 NB 构建脚本和 Java 服务入口 · 2 个文件

待验收　备齐外部依赖后编译并访问 NB 健康接口。

## P13　模型列表和状态筛选

2026-12-29　搭档 · 前端　[`model-list`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/bb9d3792e39b296c3e6a12939a7abd9a05a3f159) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/5d8599d2e7e6c0e2abf2799e021b0324c305ee9c...bb9d3792e39b296c3e6a12939a7abd9a05a3f159) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/da389fa80832d04dc62984a4e7566be1234b7a53)

- [`a1c401b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/a1c401b8e1f8ef8f3bd2fd016dc9d224fbb1b23d) 使用明确标注的样例预览模型状态 · 3 个文件
- [`bb9d379`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/bb9d3792e39b296c3e6a12939a7abd9a05a3f159) 按状态过滤模型 · 1 个文件

待验收　空列表、训练中、失败三种状态可区分。

## P14　PMWNB 与联合构建

2026-12-30　你 · 后端　[`pmwnb`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/13a5e37decefa992d273f7d8c0e28889bdfcdac0) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/da389fa80832d04dc62984a4e7566be1234b7a53...13a5e37decefa992d273f7d8c0e28889bdfcdac0) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/82881eacf09e06290203b00537d717924db9aea9)

- [`8d2bcc0`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8d2bcc0fcff7b01b0b4ab558ef9dc166e1a9798a) 同步算法组提供的 PMWNB 源码 · 21 个文件
- [`28f2972`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/28f2972f2ea9362dc3b0df3e53fae33ef220591b) 编译服务封装并校验基础 JAR · 2 个文件
- [`13a5e37`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/13a5e37decefa992d273f7d8c0e28889bdfcdac0) 统一两套算法的构建入口 · 1 个文件

待验收　核实基础 JAR 和外部库，两个服务均可访问，缺包时明确报错。

## P15　算法目录和健康检测

2026-12-31　你 · 后端　[`algorithms`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/344324695f73976a3cdb02e3c54f549d3630087b) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/82881eacf09e06290203b00537d717924db9aea9...344324695f73976a3cdb02e3c54f549d3630087b) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c7ad4c9caaa6662c26bff0f7e5efc6f506b7b28c)

- [`2a98b06`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/2a98b062ce853c82b591cce56f95e30c351343e3) 根据算法编码解析服务地址 · 1 个文件
- [`8d8427b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8d8427b7f2643784719316dab1dcf5371a09fc08) 接入算法列表和状态过滤 · 3 个文件
- [`3443246`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/344324695f73976a3cdb02e3c54f549d3630087b) 报告数据库和 Java 服务状态 · 1 个文件

待验收　服务离线可辨识，列表不返回重复编码。

## P16　训练参数选择

2026-12-31　搭档 · 前端　[`train-form`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/b17e4602ca400c0d63ff6be6807b158526a46c06) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/c7ad4c9caaa6662c26bff0f7e5efc6f506b7b28c...b17e4602ca400c0d63ff6be6807b158526a46c06) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/556903477979185613242d2267ce4820682b96c0)

- [`98454f1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/98454f1ac3693b222e9347e15f84690c6fb685e7) 在训练页选择数据版本和算法 · 3 个文件
- [`b17e460`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b17e4602ca400c0d63ff6be6807b158526a46c06) 根据算法显示参数结构并在切换时重置输入 · 1 个文件

待验收　切换算法后清除不适用参数，未接通前不允许提交。

## P17　模型查询和同步训练

2027-01-01　你 · 后端　[`model-api`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/fbacaf7b5ede0848bbc840df43a43409137a3128) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/556903477979185613242d2267ce4820682b96c0...fbacaf7b5ede0848bbc840df43a43409137a3128) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0f5c69db3e9ddc4f95ecf69f55c5cce4f5258271)

- [`1f130f9`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1f130f993c80c2552417bb03e68ebff9b509a6df) 返回模型列表、版本详情和评价属性 · 5 个文件
- [`52f245d`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/52f245d957ebdf8f29e8f7faa143ceaae8e236ca) 封装算法训练调用和模型路径 · 1 个文件
- [`fbacaf7`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fbacaf7b5ede0848bbc840df43a43409137a3128) 开放同步训练并保存执行结果 · 1 个文件

待验收　小样本训练完成后能从详情读到版本和指标。

## P18　异步任务队列

2027-01-02　你 · 后端　[`train-queue`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/927fee0c3b54e79edfd45f3655cd7f1e989775fa) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/0f5c69db3e9ddc4f95ecf69f55c5cce4f5258271...927fee0c3b54e79edfd45f3655cd7f1e989775fa) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/41d903bef7205b217be847d22fd2092145ac0c73)

- [`fd29a55`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fd29a5548fdb3012583ab1d40ede958bfc16e5ff) 建立任务队列和待执行编号集合 · 1 个文件
- [`bc955ff`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/bc955ff4dc0d4bb9085e136615d76ae533ec41d3) 随服务启停后台工作线程 · 2 个文件
- [`ed1951c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ed1951c0e47f63df022abee8797c038abe2b1aeb) 定期回收中断和过期任务 · 1 个文件
- [`927fee0`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/927fee0c3b54e79edfd45f3655cd7f1e989775fa) 开放异步训练入口并使用队列去重 · 1 个文件

待验收　任务有明确终态，重复入队和服务重启可验证。

## P19　训练提交和状态跟踪

2027-01-02　搭档 · 前端　[`job-status`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1b7351779448a61dd04b89197f9dc30134a8df03) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/41d903bef7205b217be847d22fd2092145ac0c73...1b7351779448a61dd04b89197f9dc30134a8df03) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b47b42c8336ee3733be5c6889b6e006736cc17ff)

- [`fedc7e2`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/fedc7e24bd2e9a570218c99f724d06d593cb3276) 提交训练任务并显示返回编号 · 1 个文件
- [`f643241`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f6432410d48d782de47c1ed6664f4eedd67a6467) 让 Pinia 管理后台任务与轮询 · 4 个文件
- [`1b73517`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1b7351779448a61dd04b89197f9dc30134a8df03) 切换为带参数校验和任务跟踪的训练页面 · 1 个文件

待验收　提交一次只产生一个任务，切页停止旧轮询。

## P20　模型详情与删除

2027-01-03　搭档 · 前端　[`model-detail`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/de52a9a89a0b49efaee0dd989081df1265f1f6d4) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/b47b42c8336ee3733be5c6889b6e006736cc17ff...de52a9a89a0b49efaee0dd989081df1265f1f6d4) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/035054f7957dfa42adc1c7c9a51e0c8628997e79)

- [`e0bfe8c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/e0bfe8ce2b32da6aee9b88937f80b48479f38ea2) 替换列表样例，显示真实模型及其指标 · 1 个文件
- [`44a8be1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/44a8be1f5b3da6edef020f40dc34119f6ceb12ec) 删除前确认，失败保留原列表 · 1 个文件
- [`de52a9a`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/de52a9a89a0b49efaee0dd989081df1265f1f6d4) 接入模型卡片、分页和比较，暂时关闭导出与评价入口 · 2 个文件

待验收　刷新后列表与数据库一致，删除失败还原界面。

## P21　模型包导出

2027-01-04　你 · 后端　[`model-export`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/c5639eb8677940304b519a74c6ea4698370145d9) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/035054f7957dfa42adc1c7c9a51e0c8628997e79...c5639eb8677940304b519a74c6ea4698370145d9) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ba3c622a7b32e2abd3578f6ab527d38a11114800)

- [`00cc4e3`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/00cc4e371f07b96f3fdaf5bd0012c531d27c1823) 按模型和数据版本构造导出包 · 1 个文件
- [`ec2cd96`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ec2cd961dabbba491804d87cac9e13e77660439f) 开放单个模型包生成和下载 · 1 个文件
- [`c5639eb`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c5639eb8677940304b519a74c6ea4698370145d9) 接入多模型归档与错误响应 · 1 个文件

待验收　校验包内容，缺失模型返回明确错误。

## P22　前端下载

2027-01-04　搭档 · 前端　[`download`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/6963128185768cfd79b60e5821734fe16759a678) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/ba3c622a7b32e2abd3578f6ab527d38a11114800...6963128185768cfd79b60e5821734fe16759a678) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5ab7cbe1a5bd28f77cbb42262aa5205b6cc37a10)

- [`cc40007`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/cc4000762bd1baff4af4b7742e61b5955380004b) 启用单模型导出按钮 · 1 个文件
- [`6963128`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6963128185768cfd79b60e5821734fe16759a678) 启用多选和批量打包下载 · 1 个文件

待验收　文件可打开，错误响应不会被保存成压缩包。

## P23　AI 配置和连通测试

2027-01-05　你 · 后端　[`ai-settings`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/b0f2f47093d07532b980ba31af51f43eeb701f28) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/5ab7cbe1a5bd28f77cbb42262aa5205b6cc37a10...b0f2f47093d07532b980ba31af51f43eeb701f28) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/345811967ace25489b94992495f630fa9ce93d64)

- [`583c3fa`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/583c3fa593c2efaab1936fa904401d3b95170de5) 引入配置服务与密钥读写逻辑 · 1 个文件
- [`afb354e`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/afb354e67592cb8b4b14b1224282c23be845724b) 开放读取和保存接口，仅返回脱敏密钥 · 2 个文件
- [`b0f2f47`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b0f2f47093d07532b980ba31af51f43eeb701f28) 接入上游连接测试 · 1 个文件

待验收　使用测试密钥，日志和响应不出现明文。

## P24　设置弹窗

2027-01-06　搭档 · 前端　[`settings`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/5c98735f5965ea76c15bb26fb0ee7c96e6c27654) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/345811967ace25489b94992495f630fa9ce93d64...5c98735f5965ea76c15bb26fb0ee7c96e6c27654) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/cc275f0176127e601f23668b91020e875b8e4a53)

- [`01fc74c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/01fc74c9b2ff8b4e7c0ce91a361e9d1515b98506) 提供设置查询、更新与测试请求 · 1 个文件
- [`5c98735`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5c98735f5965ea76c15bb26fb0ee7c96e6c27654) 从顶部导航打开配置对话框 · 2 个文件

待验收　关闭重开不会回显完整密钥，失败可重试。

## P25　数据集分析接口

2027-01-06　你 · 后端　[`stream`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/11a43e4440aa734f7d065e0d4195794d1d76d168) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/cc275f0176127e601f23668b91020e875b8e4a53...11a43e4440aa734f7d065e0d4195794d1d76d168) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/646554cd75996c87c73a4a92bb4b2d5e64412231)

- [`5e11e09`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/5e11e098dcad69ceef0824ed3bb321246c2f9153) 统一 SSE 事件和流响应格式 · 1 个文件
- [`c786c48`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/c786c48bab95fbb4031fda9491e31241814932d3) 接入分析缓存和不可用时的回退结果 · 3 个文件
- [`11a43e4`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/11a43e4440aa734f7d065e0d4195794d1d76d168) 开放分析事件流 · 1 个文件

待验收　用模拟服务验证首包、结束和异常三个事件。

## P26　数据集分析弹窗

2027-01-07　搭档 · 前端　[`data-analysis`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/f65ee985b7171098cc940cb01d6ab80528f79a03) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/646554cd75996c87c73a4a92bb4b2d5e64412231...f65ee985b7171098cc940cb01d6ab80528f79a03) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1cb7e410fd5b68fd6a61f0fc385aede5bb8b373d)

- [`0daf9b8`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/0daf9b87d1dd85ba747f99b43528a66f9bb1d0f4) 显示流式结果和分析状态，先用纯文本 · 1 个文件
- [`696e63f`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/696e63fc68bbc1d672afabaa08306b192f55f5f3) 离开页面时统一取消请求并清理对话框状态 · 1 个文件
- [`f65ee98`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f65ee985b7171098cc940cb01d6ab80528f79a03) 渲染经过净化的 Markdown 内容 · 1 个文件

待验收　切换数据集后旧请求不再写入，输出安全渲染。

## P27　模型评价

2027-01-08　你 · 后端　[`evaluation`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/8c12a3735c4b055fa960aeaee18f4ae578633f7e) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/1cb7e410fd5b68fd6a61f0fc385aede5bb8b373d...8c12a3735c4b055fa960aeaee18f4ae578633f7e) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/906c6ebb2b3f2771ed909f5d4d2511a0b89f69b9)

- [`07f4266`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/07f4266a61fad3f70435447f098ff318d13f860f) 接入模型评价上下文及规则回退 · 1 个文件
- [`b641c9b`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/b641c9bc755c4c5000b2a8cb1c51389ce49abf1e) 返回已有评价并检查指标是否仍有效 · 2 个文件
- [`8c12a37`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/8c12a3735c4b055fa960aeaee18f4ae578633f7e) 支持流式生成评价 · 1 个文件

待验收　无模型、无指标和正常评价三条路径均验证。

## P28　联通模型评价与训练页面

2027-01-08　搭档 · 前端　[`risk-view`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/265eef1ac912a2b8c444a06f7d5d2463211e678c) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/906c6ebb2b3f2771ed909f5d4d2511a0b89f69b9...265eef1ac912a2b8c444a06f7d5d2463211e678c) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/f9b0ca9668cfdf16f0beeca8bf58faaca9f81bb6)

- [`ba33505`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ba335057c7e9833810845cba1e7d32ccb57ced67) 开放模型评价入口和结果查看 · 1 个文件
- [`d1c0c6c`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/d1c0c6cf02008ccb32d3a12d619e5815529176e9) 启用评价报告导出 · 1 个文件
- [`265eef1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/265eef1ac912a2b8c444a06f7d5d2463211e678c) 恢复路由切换时的页面标题 · 1 个文件

待验收　从模型进入评价，切换模型不会残留上次内容。

## P29　前端收尾

2027-01-09　搭档 · 前端　[`ui-check`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/1716ab1fa71430a26a82d0f81e1f442bfebd4644) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/f9b0ca9668cfdf16f0beeca8bf58faaca9f81bb6...1716ab1fa71430a26a82d0f81e1f442bfebd4644) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/7842b5d3e016bdfb457ad8bfb7548f46500a4e27)

- [`1716ab1`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/1716ab1fa71430a26a82d0f81e1f442bfebd4644) 移除过渡导航样式，保留正式页面布局 · 1 个文件

待验收　全新安装后构建通过，上传到评价的页面流程走通。

## P30　本地启动与版本核对

2027-01-10　你 · 后端　[`run-local`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/tree/3369d22854258f0b6edf127c05e7592ab4892652) → `main`　[差异](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/compare/7842b5d3e016bdfb457ad8bfb7548f46500a4e27...3369d22854258f0b6edf127c05e7592ab4892652) · [模拟合并](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/9920f463ac0101a3f7c613a50690260c711c4c48)

- [`ba9de80`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/ba9de802ebbb6087eb4ae92948b89f0264169808) 接入正式应用入口、路由和静态资源回退 · 1 个文件
- [`6957269`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/6957269e3c1e35cd44eb0bf11d1700a642b22a41) 整合 Windows 启动、停止与端口检查 · 2 个文件
- [`3369d22`](https://github.com/lky-penguin/Bayesian-Platform-Rehearsal/commit/3369d22854258f0b6edf127c05e7592ab4892652) 说明迁移来源和运行依赖，排除临时目录 · 1 个文件

待验收　冷启动、训练、导出、评价、停止均实测，80 项哈希逐条核对。
