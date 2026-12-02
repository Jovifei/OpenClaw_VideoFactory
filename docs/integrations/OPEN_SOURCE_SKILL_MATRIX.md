# 开源 Skill / 工具 / 项目采用矩阵

更新：2026-12-02。既有采用依据来自当前源码、provenance 和已保留的证据。本次补充创作者一手工作流和开源候选评估，实施顺序和验收见[主题到发布包执行方案](../TOPIC_TO_PUBLISH_EXECUTION_PLAN.md)。

**OpenMontage 已有选取并适配的源码，MoneyPrinterTurbo 已有文案草稿 adapter。** 旧“仅方法参考”的记录不适用于当前代码。详见 [当前审核](../PROJECT_REVIEW.md)、根 LICENSE、THIRD_PARTY_NOTICES 和 third_party/openmontage/PROVENANCE.json。本页不改变已有许可证或第三方义务。

## 1. 已采用的组件：保留，不重建

| 组件 | 实际职责/证据 | 采用边界 |
|---|---|---|
| FFmpeg / ffprobe | 合成、H264/AAC、完整解码、媒体检查；012新增从最终visual master提取审阅资产 | 不拥有任务状态。CPU/NVENC运行资格仍需本机证据 |
| Remotion | TechnicalExplainer、Flash、RC高通、语音cue动画；现有layout-utils固定4.0.500 | 既有视觉引擎，不升级锁文件、不自动下载浏览器、不接管SQLite |
| PySceneDetect | reference_video.py 本地scene boundary/pace | 分析只读授权素材，不拿参考帧做原创画面 |
| faster-whisper | 可选参考音频ASR，现有缓存 | 普通自生成TTS直接用脚本/实测时序，不强制再跑ASR；缺缓存不下载 |
| MoneyPrinterTurbo | phase1_mpt_script_drafter.py / phase1_topic.py，v1.3.5、eb8c23757e098a07bbcd93b3b50e252fc8d1869a | 只消费候选文案；不接入MoviePy渲染、自动cross-post或第二套状态；在线Provider需既有授权 |
| OpenMontage | third_party/openmontage 生产检查、pipeline manifest、只读Backlot等，cd9f3c1f03368be87b140af494914b8ee4e3c7a4 | 源码适配且有AGPL声明；SQLite仍唯一状态权威，不扩展独立写状态/第二后端 |
| luoluoluo22/jianying-editor-skill | 已选可选编辑后端；现有SAMI/字幕能力沿用 | 一个Job只允许一个编辑后端；核心交付必须已有MP4，禁止自动导出/发布 |

## 2. 方法借鉴：本轮没有复制这些项目的源码

| 项目 | 值得采用 | 不引入 |
|---|---|---|
| HITsz-TMG/VideoClaw | 阶段Artifact、检查点、人可介入、可恢复/可修改 | 第二套VideoClaw前后端/DB、强制云生成模型 |
| AnthusAI/Babulus | narration-first、scene/cue的时间到帧映射；012在既有微秒合同内独立实现帧范围 | 新DSL、新TTS、第二份timing权威 |
| outscal/video-generator | 脚本/导演/音频/素材/code分工，逐场景迭代 | agent runtime替换、自评分冒充事实/人审；未完成许可审核前不复制 |
| Agents365-ai/video-podcast-maker | research→script→TTS/timing→Remotion方法 | 原记录CC BY-NC 4.0下的代码/模板不得未经许可直接搬入可能商业路径 |
| Jovifei/ian-fenzhu-illustrations | style/persona/composition规范 | 上游sample、自制/AI临时角色不是Jovi最终原始IP资产 |
| Code2MP4/OpenReels等 | 合同、archetype、成本/局部重试的研究方向 | 不因仓库名称/评分系统就宣称已经集成或可自动通过 |

## 3. 2026-10 已落地的吸收

`TechnicalExplainer一次渲染 → 最终visual master → FFmpeg按帧派生PNG/场景片段 → master SHA与解码帧数校验`。

既有媒体合同保持，新增实现及真实FFmpeg测试见 `scripts/lib/phase1_review_artifacts.mjs` 与 `tests/video/phase1_review_artifacts.test.mjs`。没有新增npm/pip依赖、模型、第三方vendored文件。单次renderMedia调用已可静态测试；完整性能收益和Windows渲染仍需本地Codex测量。

## 4. 延后，不能阻挡 Phase 1

ComfyUI approved workflow/创意B-roll、WhisperX更精细对齐、Auto-Editor长口播初剪、Real-ESRGAN非事实图放大均延后。技术事实（代码、电路、协议、公式、时序）不用不受控生成图替代。新增模型/节点、预算、GPU资源需授权。

CapCut Mate、其他Jianying MCP保持隔离候选，不能与已选编辑后端同时控制一个Job。OpenClaw/Feishu/larksuite CLI、选题卡与Cron属于Phase 2，不是当前自动出片前提。n8n/LangGraph/Temporal及其他全链工厂不作为第二编排层。

## 5. 当前 Skill 路由与政策

Topic/verified research → script-storyboard-director → media-asset-curator → audio-subtitle-engine → remotion-layout-engine/现有FFmpeg → video-quality-gate → local MP4 + review package。剪映可选。

授权Reference → reference-video-analyzer → 去内容化抽象/original brief → 同一生产链 → difference evidence + Jovi原创性审阅。

Aspect是Job合同，支持1080×1920和1920×1080；mascot默认off，opt-in必须Jovi原始资产+receipt；无角色不应阻断正常技术视频。音频实测timing是时间权威。Phase 1验收profile按当前schemas，不能用历史文档偷换。

## 6. 创作者与开源项目逐项借鉴

「吸收」指把可验证的做法用于本项目的设计，实施和证据由相应 W 包交付。创作者耗时是其个人项目记录，厂商文档是能力说明，本机通过以实际运行产物为准。凡借用源码、模板或素材，先核实对应版本、许可证和素材授权；个人品牌与样片不直接带入。既有 OpenMontage 等集成状态见第 1 节。

| 来源与证据 | 吸收项及落点 | 吸收范围、验收与回退 |
|---|---|---|
| **陈与小金，2026-10-13**。5:47 作品公开三轨、逐段对比、人工处理字幕。作者记初剪到导出 4 天，21 次独立跑画面约 142 美元。 [作者制作幕后](https://chenyuxiaojin.github.io/vibevideo/2026-10-13-workflow/) · [公开仓库](https://github.com/chenyuxiaojin/vibevideo) | **吸收方法，W1/W2/W3。** 把真实操作、独立旁白和技术叠图用 cue 对齐，在现有场景计划记录段落版本，预览逐段复核。 | 首条项目介绍可单独重录一段并核对对应 cue，旧候选保留。每条都启动大量 agent 或照搬画幅、字幕风格，会破坏可比性和预算控制。 |
| **H_H，2026-09-12**。作者用 Mac 的官方 MCP 把 18 个 4K 素材剪成 2:48，报告音轨调用显示成功而产物未变化。 [作者实操](https://note.com/h_h_b/n/n4f0717664f74?hl=en) | **吸收方法、条件试验，W3/W4。** 按素材抽关键帧做审阅总览，按源帧入出点装配，保存并读回真实轨道，验证导出。 | 隔离三镜素材，检查重连、轨道、音频和最终 SHA。Windows 的本地能力待实测。某些字幕动作需人工完成或用合格的 SRT；失败保留现行后期和标准 MP4。 |
| **Javier Cazares，2026-10**。本人写稿录音，Claude Code＋HyperFrames 做竖屏初剪、字幕和随口播图，批准后渲染。 [作者指南](https://javiercazares.dev/guides/reel-pipeline-guide-en.pdf) | **吸收方法，W2/W3/W5。** 严格保留原声，先低成本预览，再按 Jovi 的分段意见返工。输出可审核的字幕和封面。 | 术语、末词和字幕真实试听；口播不因目标时长截断。试片先使用现有模板，HyperFrames 许可和本机验证另记。 |
| **Kirk Kodre**。作者公开 OBS 录制、Descript 产出裁剪点、Remotion Studio 预览和叠图的实例。 [作者工程及步骤](https://github.com/vyn-store/claude-code-video-editing) | **吸收方法，W2/W3。** 输入口播与剪辑点独立存档，通用字幕/技术标注组件可复用，工程画面后验。 | 不绑定 Descript。采用现有本地分段和预览；保留用户真实声音和时间对应关系。 |
| **Ashraf Chowdury 的 programatic-demo**。工程实跑 Playwright 网页操作，Remotion 加点击缩放及光标，作者报告精确时刻和备用采集限制。 [项目与录制步骤](https://github.com/ashrafchowdury/programatic-demo) | **吸收方法，W3 首条优先。** 可批准网页流程从固定测试数据开始，录真实动作，登记版本、源素材 hash 和 cue。 | 重跑后逐项核对 UI 控件与事实，记录有时间戳和无时间戳采集差异。窗体录制失败时复用已授权录屏或明确显示静态截图。 |
| **Ludwig Kienle 的 Electron 教程**。作者对真实应用逐帧拍摄，后续新增功能只补一章并拼接。 [教程工程和制作记录](https://github.com/LudwigKienle/ai-video-production-editor/blob/main/tutorials/first-10-minutes/README.md) | **吸收方法，W3。** 镜头按产品和操作版本管理，可对照同样布局、数据和焦点重录一段。 | 更换一章后其余章的来源与内容不变，复查跨章声画同步。ElevenLabs 为该案例自己的选择，本项目继续用通过 W0 的语音路径。 |
| **WhiteTowerAI/cut-as-code**。公开仓库、可读时间线、裁剪审阅和成片源时间对照。 [项目与演示](https://github.com/WhiteTowerAI/cut-as-code/) | **吸收方法，W1/W2。** 用已有 scene/timing 加 `[in, out)`、素材 SHA 和 source-to-program 映射，保存裁剪理由和审核反馈。 | 单镜头可追到源和成片帧；失效源/逆向时间范围失败关闭；每条 Job 仍由现有 SQLite 管理。避免额外编辑 DB 或强制引入 OTIO。 |
| **HeyGen HyperFrames**。官方最新核对 `v0.10.9`，HTML/GSAP 路线具备浏览器预览、检查与渲染。 [发布页](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.9) · [布局和动效检查](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/references/lint-validate-inspect.md) | **条件试验，W3 后。** 用于一段品牌开场、商品过渡或字幕卡，导出片段作为可选素材。 | 同源同帧数对比成本、可读性、透明/字幕时序与 Windows 复现，禁止依赖未授权下载、外传和模型。技术语义由人审，失败用现有 Remotion 模板。 |
| **VIVID，2026-11-16**。论文和公开仓库记录媒体证据的版本、时间戳及审阅修订回路，完整托管渲染要求 Linux。 [论文](https://arxiv.org/abs/2611.20688) · [实现仓库](https://github.com/yuwenhan07/VIVID) | **吸收方法，W2/W3。** 将源 SHA、抽帧、术语转写、cue、错误和最终帧绑定到现有审阅包。 | 机器检查后仍做真实人工试听和技术图核对。论文数据不作为 Windows 或工程内容的实测证据，暂不接入其托管执行。 |
| **Blackmagic 官方 Resolve Studio MCP**。21.1 公告与 Studio 矩阵和 21.2.1 更新可复核。 [21.1 公告](https://www.blackmagicdesign.com/media/partial/release/20260908-03) · [版本能力矩阵](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf#page=4) · [更新说明](https://www.blackmagicdesign.com/support/content/readme/26c0f3fee6c042a09b025c5d14accb01) | **条件采用，W4 首选 Studio 路线。** 只在有许可的本机试验工程中测试导入、排轨、导出、保存重开及读回，同一个源剪辑表可重试。 | 最终编辑器依速度及质量对照决定。免费版试 FCPXML＋SRT，由人通过界面导入。复杂转场、标题和效果取决于交换格式，逐项核对。 [时间线交换兼容表](https://opentimelineio.readthedocs.io/en/v0.18.1/tutorials/feature-matrix.html) |
| **samuelgursky/davinci-resolve-mcp**。社区桥接有本地控制和写操作防护。 [维护者仓库](https://github.com/samuelgursky/davinci-resolve-mcp) | **研究、按缺口试验，W4。** 学习计划、审阅、修改、回读和审计。官方 MCP 能覆盖就直接用官方；需要额外能力时先验证精确版本、许可和实际工具。 | 旧 MCP 环境准备不代表当前版可用。不采用绕开 Studio 许可的路径；桥接失效时回标准 MP4/现行剪辑。 |
| **OpenMontage、MoneyPrinterTurbo**。当前源码与引入记录可复查。 [OpenMontage 上游](https://github.com/OpenMontageInc/OpenMontage) · [本项目 MoneyPrinterTurbo 接入](MONEYPRINTER_TURBO_SETUP.md) | **保持已适配组件，W0/W1/W3。** OpenMontage 的 manifest、生产检查和只读 Backlot 已有选取适配，继续沿用原出处和许可；MoneyPrinterTurbo 仅文案候选。 | AGPL-3.0-only 来源及现有 notices 保留，升级或再复制单独核对。I2C 凭证仍受门禁，不能为促成试片把新视频生成 API 当作文案 provider 或偷偷回退。 |

## 7. 本机 DaVinci 历史记录与新方案

最近安装记录（2026-10-11）：samuelgursky/davinci-resolve-mcp v4.10.4，commit 8911bd24aee76894238924317a461005dd013d94，E:/AI_Tools/Other/DaVinciResolveMCP 的 Python 环境已准备。Resolve 本体、实际桥接、剪辑、导出未验证；本次未重查该服务/安装状态，不代表编辑器可用。原试验计划从 archive/pre-cleanup-20261023 查回。

参考最新官方能力，W0 先盘点实际版本及许可，然后按 W4 选官方 Studio MCP 或文件交接。记录的是实测能力而非接口总数；同一个 Job 只使用一个已选编辑器路径，比较时用隔离的试验工程，最终审核仍绑定实际成片。
