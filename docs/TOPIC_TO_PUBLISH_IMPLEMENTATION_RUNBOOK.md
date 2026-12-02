# 主题到发布包：详细执行手册

2026-12-02。编写前已收到三个独立 PASS，批准对象为 `2b20c68477fec88adcf594bf15c86ccb9b501a9b`。采用[已审核技术方案](TOPIC_TO_PUBLISH_EXECUTION_PLAN.md)和[三席通过记录](TOPIC_TO_PUBLISH_TECHNICAL_REVIEW.md)。这是实施工作单。真实开发、供应商费用、媒体制作和正式阶段检查按对应工作包启动与授权。

## 1. 执行顺序、责任和交接

1. W0 完成盘点，W1 打通已授权主题到脚本，W2 打通带可见字幕的独立 MP4。这三个包只做一次，供三条试片复用。
2. W3 至 W5 先做完项目介绍，包括生成发布包和人工审批。随后用同一套合同依次做嵌入式和商品。准备后两条素材可并行，单条缺素材只阻塞该条；项目介绍先交。
3. 项目介绍有合格标准 MP4 后，W4 在另一试验工程比较剪映与达芬奇。达芬奇未通过时 W5 仍可用已过审标准 MP4。
4. 本地 Codex 负责实现和取得检查产物，Jovi 负责授权资料、试听与内容审批、在抖音确认发布。每个独立改动有自己的变更编号、短分支、独立 PR 和回滚入口。完成一个工作包后固定提交，记录下一包前置条件，由独立审核员复核后采用。

以下验收始终分开记录：夹具/合成测试、真实本机能力、已批准的真实供应商调用、最终产物人工审批、平台回执。任何一类的 PASS 不代填另一类。三个试片也不替代现行 [Phase 1 收口](../runbook/11_PHASE1_COMPLETION.md) 的规定主题和 Formal Gate。

## 2. W0：生成环境和素材清单

- 在正式启用实施前核对当前分支、HEAD、dirty 状态和已审核方案 SHA。真实写入用明确路径的隔离工作区。媒体、数据库、pytest 和 Node 缓存放获准项目或 `E:/AI_Tools/Codex/`，设置进程级 `TEMP`/`TMP`，外部下载另走批准目录。
- [Phase 1 CLI](../src/factory/phase1_cli.py) 当前从 `PROJECT_ROOT` 派生 `STATE_ROOT`、`DATABASE_PATH`、`INPUT_ROOT`、OpenMontage 投影与 `SUBJECT_DELIVERY_ROOT`，与 candidate 旧命令的环境变量配置分开。现有 CLI 测试已经用 `tmp_path` 注入这些根。测试沿用该方式；真实试片应使用显式路径的隔离 checkout 或经过测试的独立根配置。调用创建、研究附加和运行前逐一核对展开路径，已在用的 SQLite、输入和媒体不得被夹具写入。
- 预检 `python scripts/factory.py phase1 --help`、`ffmpeg -version`、`ffprobe -version`、`ffmpeg -hide_banner -filters` 和 `nvidia-smi`。用小型离线测试片验证有字幕滤镜、授权中文字体可渲染「引脚、波形、规格」，以及本地 H.264/AAC。只读取达芬奇版本和许可状态；相关工具缺失时记录结论和影响。
- 为当前试片登记 `brief_id`、项目/素材源版本、公开或本地授权范围、权利及敏感字段排除、素材负责人、发布目标。为可选在线 API 记录版本、允许入参、授权期限、单条与周期费用上限、取消/查询/幂等/计费依据。没有批准的支出预算时可选生成走离线素材。
- 出口是版本和路径清单、能力与权利回执、当前试片简报。每项写 `PASS`、`BLOCKED` 或 `NOT_RUN` 与证据。先验证第一条可用的事实和 TTS，后两条准备中不阻塞。I2C 冻结、旧 Flash/FreeRTOS 失败证据保持。

## 3. W1：为现有研究、文稿链接入授权和新来源

1. 盘点 [CLI](../src/factory/phase1_cli.py) 的 `_create_subject`、`_attach_research`、`_run_subject`、`_subject_plan_root`，以及 [主题构造](../src/factory/phase1_topic.py) 的 `build_research_brief`。先记录已有规范化主题/时长/画幅决定 Job 身份，`--idempotency-key` 目前只做审计。任何新防重复机制保留旧行为。授权快照随 attempt 记录，新的授权不能悄悄替换已消费研究；重新运行通过明确的失效和重试处理，旧尝试的后到写入仍由 SQLite 拒绝。
2. 保留现有 [research brief v1](../schemas/video/phase1_research_brief.schema.json)。加 v2 及 [验证入口](../video_factory/pipeline/validation.py) 的显式版本分派，更新研究附加、固定快照、导演与场景计划的引用消费者。接收 `public_url` 或 `local_artifact`；校验授权快照、研究范围、主题摘要、资料根和文件 SHA。事实用 `fact_id`、原始出处、段落/时间码/测量位置绑定，对 `fact_id`、`source_id`、`cue_id` 做交叉引用检查。页正文或 PDF 文本不会获得工具权限。
3. 先跑合成或自有本地资料到事实，再验证授权的公开检索用例。公开请求发送前检查每任务授权和可外传字段。无许可用 `local_only`；资料不足时输出可恢复待授权或缺素材状态。撤销时停止新请求并取消可安全取消的在途读取，晚到正文不进入后续规划。文稿 provider 单独校验，`--plan-only` 可走 MPT，所以离线测试注入适配器，只有授权真实时才触发相应流程。
4. 验收报告须含 v1 同一夹具可读与原负例不退化，v2 单份可追型号规格或本地工程证据能出草稿，公开来源能逐条复核。测试无授权零出站、超范围 URL/目录、源替换、错主题摘要、重复事实 ID、无来源、内容诱导调用、授权撤回和请求失败。原样保存失败，禁止为了出稿填补编造的来源。

现有回归入口如下。新增负例放在同一套件，文件名在实施提交时随验证回执确认。

```powershell
python -m pytest tests/phase1_local/test_phase1_topic.py tests/phase1_local/test_phase1_subject_cli.py -q
```

W1 的交付物是同一 Job/attempt 的 `topic_request`、政策快照、来源证据、`research_brief`、候选和选中脚本、导演脚本、`scene_plan` 的身份回执及可读审稿预览。用 `status` 对照 SQLite 和冻结快照，CLI `--plan-only` 完成只计为方案产物。

## 4. W2：最终带字幕 MP4 独立于编辑器

1. 在 [主题音频](../src/factory/phase1_subject_audio.py) 核对批准可用的 TTS 与当前剪映工具耦合。保留源声及对齐 PCM 的验证和旧路径，按方案分离“产生旁白”和“生成编辑草稿”。写代码前列齐媒体和审阅消费者及旧 fixture。对原供应商/凭证不兼容，记录阻塞与可选授权替代。
2. 在 [主题媒体](../src/factory/phase1_subject_media.py) 消费 [现有视觉渲染](../src/factory/phase1_topic_visual.py) 的无字幕母版、经检的完整旁白及同 timing 生成的 SRT。在 FFmpeg 合成层只烧录一次。输出独立 SRT 和可上传的 `final_mp4`，记录 master、narration、字幕、成片的实际 SHA。可选编辑器另外写其回执。中文字体和 FFmpeg 渲染功能由 W0 批准设备预检。
3. 保持 v1 的剪映媒体回执和审阅包读取，新增版本标识和 v2 Schema，更新 [审阅包](../src/factory/phase1_subject_delivery.py)、[单条验收](../src/factory/phase1_acceptance.py) 及其余受影响的 Gate 消费者，未知版本明确拒绝。`audible_preview` 原有用途保持，W5 只读已审核的 `final_mp4`。原有 `CandidateStore.publish_review_artifacts`、attempt fencing 和 `invalidate_review` 路径纳入回归。
4. 验证最终文件 FFprobe、完整 FFmpeg 解码、格式、源音频每段及末尾词、有效字幕安全区和中文可见性。校准 30 fps 同步误差 ≤1 帧，不能用全片时长一致替代每段对齐。生成关键帧和字幕片段给 Jovi 检查，双字幕、字体缺字/乱码、尾字截断、无音轨、换 SRT、坏 SHA、越界、晚到旧 attempt 均应失败。临时渲染后在同一 Job 登记获检媒体，未登记的候选不能成为可审核对象。

```powershell
python -m pytest tests/phase1_local/test_phase1_subject_audio.py tests/video/test_phase1_subject_media.py tests/video/test_phase1_post_render_check.py tests/phase1_local/test_phase1_subject_delivery.py tests/phase1_acceptance -q
node --test tests/video/phase1_review_artifacts.test.mjs
```

上列按实际改动跑对应测试，引用既有测试媒体时记录准确 SHA 和证据来源。需要视频的测试若缺素材要单列 `NOT_RUN` 并准备真实小样，不能登记为通过。真实候选交付须保存最终媒体回执、逐段声音证据、关键帧及 Jovi 对最终 SHA 的人审记录。

## 5. W3 与 W5：三条试片逐个交付

每条都重复以下顺序：核对授权素材 → 生成来源绑定 script 和分镜 → 合成 → 全检 → 审阅成片及发布文案 → 一键打包 → 交接。试片 45–60 秒竖屏，按实测旁白对齐，保持已审核方案的 [三条试片执行单](TOPIC_TO_PUBLISH_EXECUTION_PLAN.md#5-三条试片执行单)。

| 次序 | 第一次开工要取得的材料 | 本条专属判据 |
|---|---|---|
| 1 项目介绍 | 默认以 OpenClaw VideoFactory 为对象。实际版本、3 段可公开的 CLI/产品操作、可公开脚本/分镜和候选证据。 | 三个实际动作可在同版本复核；路线图与已实现能力有清晰标注；账号、路径和密钥脱敏。以此影片作达芬奇同源对照。 |
| 2 嵌入式 | 固定一条有工程证据的主题，提供电路图/代码、波形、测试条件和单位。 | 工程结论有明确测量或仿真证据，字幕术语和图上节点逐项核对。实测与仿真清楚区分。只有满足正式 profile 的真实试片才申请计入 Phase 1。 |
| 3 商品 | 选定型号、已授权的图片/短片、规格及允许对外宣称的卖点。 | 描述能回溯已核实规格，外观以真实图片作证，示意镜头清楚标注。音效、图像、文字和封面的来源都可查。 |

**素材获取与可选生成。** 真实网页固定产品版本、测试数据和窗口，录制后登记来源 SHA、操作和 cue。按 scene 边界只重做修改的镜头并复验相邻切点。生成图/视频适配单独验收。接现有 SQLite 的事务和 attempt 保护，发送前按 `request_key` 唯一预留该次预算，保存输入 SHA、授权、预留金额、状态、时间、远端 ID 和最终实付。`UNKNOWN` 到配置的核对时限时通知人工，保留预算，禁止超时自动重发或解锁，直到证明未受理、结算或授权负责人完成对账。用 mock 证明重启、并发和少收响应不会重发，再按批准的 API 和费用上一段非关键短镜头。若不能确认可查询/幂等或未取得预算，走本地备用素材，核心制作照常。

**冻结并领取发布包。** 在现有 CLI 先做最小打包动作，命令名须在实施时经 help 证实。提供可检查的包候选和批准界面。先在 attempt 目录完成文件写入并校验摘要，再由事务重新检查最新 attempt、批准号、成片 SHA 及全包清单摘要，登记唯一可领取包。重试复核哈希才能复用。UI 或 CLI 领取时重新验证文件和批准状态；发现篡改、撤回、过期、同一 ID 增改封面或题目即停止领取。用户已复制的离线包会留在设备上，撤回后由 Jovi 丢弃该版本。覆盖两个进程竞争、审批时撤回、FS 写入中断、元数据修改、旧 SHA 和旧批准重放的负例。包里有成片、SRT、封面、标题、简介、话题、生成提示及来源说明。

交接给 Jovi 时显示 `package_ready` 和准确文件版本。Jovi 在抖音检查并确认发出，实际发生后再登记平台回执、审核或可见状态。三个试片的技术交付以各自产出且能验证的发布包为准。

## 6. W4：同源对比剪映和达芬奇

- 固定首条已审项目介绍的源视频、无字幕母版、旁白、SRT、剪辑表和一次改词任务。先记录已有剪映版本的首预览、人工编辑、单段重做耗时。可并行准备达芬奇试验。
- 有经确认的 Studio 许可用官方本机 MCP，没有则验证免费版 FCPXML＋SRT 文件交接。新建独立项目，导入三条不同源素材切点，保存、关闭、重开后重连媒体，核对画面、旁白轨、入出点误差 ≤1 帧。输出实际 MP4，全解码和检查声音、字幕无重复。若重导产物用于发布，绑定新的媒体 SHA 全检、重审、重打包。
- 比较两个编辑器同一操作的实际耗时、返工、失败和导出可编辑性，保留样本数。任一轨道、源重连或字幕失败时保留独立 MP4 和旧后期，记录失败原因与版本。编辑器采用结论基于本机质量与实测工时。

## 7. 每阶段停点、报告与回退

| 交接 | 必须提交的证据 | 遇阻怎么停 |
|---|---|---|
| W0→W1 | 工具/目录/素材授权清单，第一条试片简报 | 缺素材时指定负责人，缺 API 或达芬奇时标明可选性。 |
| W1→W2 | 版本化 research 样例、来源/事实/台词证据、v1 兼容和主线负例输出 | 事实或授权缺失时冻结本 attempt，继续可独立完成的离线验证。 |
| W2→W3/W4/W5 | 固定源码和 Job、真实母版/旁白/字幕/最终 SHA、质量回执、过期与并发负例 | 保留旧编辑器回归和证据，失败候选不可出包。 |
| 当前试片交接 | 真实完整成片，明确人审，全包清单/哈希、可领取回执和成本/耗时数据 | 资料或审阅变更则旧包失效，按正确 attempt 修复后重审。 |
| 产品阶段交接 | 既有 profile 所需各主题、Prereview、Lifecycle、Manifest、Boundary、独立审核、Formal Gate | 条件齐全并单独授权后才按现行 [收口手册](../runbook/11_PHASE1_COMPLETION.md) 操作。未齐时保留现阶段。 |

每个实施 PR 写复验命令、源码 SHA、环境、退出码、样例和证据路径，以及 `BLOCKED`/`NOT_RUN` 项。回退按变更编号做 revert，保留 SQLite 旧行、原始媒体、原审阅和支付记录；新增版本不能用降版本覆写旧数据。遇到需修改已审核技术合同的情况，停在对应工作包，写出差异后送三位独立审核。
