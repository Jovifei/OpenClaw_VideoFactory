# 文档索引：按功能与历史归类

Updated: 2026-11-28 · 变更编号：DOCS-20261128-001

四个被 PROJECT_STATUS.yaml 等调用的权威入口保留原路径；其他说明按功能归类。历史方案和具体作品版本分别保存，全部原文档均保留，没有执行删除。

## 当前权威入口

| 功能 | 文档 | 使用边界 |
|---|---|---|
| 需求与验收 | [PRODUCT_REQUIREMENTS.md](PRODUCT_REQUIREMENTS.md) | 用户目标和产品边界 |
| 架构与模块 | [CURRENT_ARCHITECTURE.md](CURRENT_ARCHITECTURE.md) | 以当前源码/证据核对实现 |
| 阶段与门禁 | [PRODUCT_PHASES.md](PRODUCT_PHASES.md) | 路线不是自动执行队列 |
| 主题到发布包 | [TOPIC_TO_PUBLISH_EXECUTION_PLAN.md](TOPIC_TO_PUBLISH_EXECUTION_PLAN.md) | 六个实施工作包、三条试片及各步验收 |
| 技术关卡 | [三席独立审核](TOPIC_TO_PUBLISH_TECHNICAL_REVIEW.md) | 初审、修订及同一版本的通过证据 |
| 执行手册 | [主题到发布包实施手册](TOPIC_TO_PUBLISH_IMPLEMENTATION_RUNBOOK.md) | 审批后的代码任务、测试、试片和交接 |
| 审核与证据 | [PROJECT_REVIEW.md](PROJECT_REVIEW.md) | 历史记录必须按日期/SHA 理解 |
| 当前任务与交接 | [todo](../tasks/todo.md)、[CURRENT_HANDOFF](../handoff/codex/CURRENT_HANDOFF.md) | 不凭旧任务自动续做 |

## 功能文档

| 目录 | 文档 | 职责 |
|---|---|---|
| governance | [MAINTENANCE.md](governance/MAINTENANCE.md) | 维护、协作、恢复与停止条件 |
| governance | [HISTORY_AND_DECISIONS.md](governance/HISTORY_AND_DECISIONS.md) | 仍有效的决定；已从误放的 archive 移出 |
| reference | [REFERENCE_VIDEO_ANALYSIS.md](reference/REFERENCE_VIDEO_ANALYSIS.md) | 授权参考分析和原创重构 |
| reference | [REFERENCE_TOOL_MATRIX.md](reference/REFERENCE_TOOL_MATRIX.md) | 分析工具能力与证据边界 |
| integrations | [OPEN_SOURCE_SKILL_MATRIX.md](integrations/OPEN_SOURCE_SKILL_MATRIX.md) | 创作者、开源项目、逐项吸收、版本和许可 |
| integrations | [MONEYPRINTER_TURBO_SETUP.md](integrations/MONEYPRINTER_TURBO_SETUP.md) | 文案草稿适配器说明 |
| integrations | [FEISHU_LARK_CLI_INTEGRATION.md](integrations/FEISHU_LARK_CLI_INTEGRATION.md) | Phase 2 条件性集成，本次不启动 |
| brand | [PINK_PIG_CURRENT_POLICY.md](brand/PINK_PIG_CURRENT_POLICY.md) | 品牌、原始资产与 opt-in |
| security | [SECURITY.md](security/SECURITY.md) | 安全与信任边界 |
| security | [SECURE_INSTALL_GUIDE.md](security/SECURE_INSTALL_GUIDE.md) | 安装、来源与权限检查 |

安装脚本引用的 [旧安装入口](SECURE_INSTALL_GUIDE.md)保留为跳转说明，不复制第二份规则。

## 作品与版本

| 作品 | 文档 | 适用边界 |
|---|---|---|
| 逐星推广 | [文案 V2](deliverables/website-product-promo/WEBSITE_PRODUCT_PROMO_COPY_V2.md) | 保留当时设计，不代表网站当前能力 |
| 逐星推广 | [文案 V3](deliverables/website-product-promo/WEBSITE_PRODUCT_PROMO_COPY_V3.md) | 对应当时 v1.0.18 画面，不能据版本号判定 V2 可删 |

## 历史归档

[archive/README.md](archive/README.md)按历史架构、计划、品牌设计和审核分类全部旧方案。历史只解释过去，不覆盖当前需求、源码、Schema 或证据；旧文件原路径保留，只修失效链接。

更早已精简的过程文件从 Git 标签 archive/pre-cleanup-20261023 按原路径查回，见 [历史恢复](governance/MAINTENANCE.md#历史恢复)。

## 必须执行的流程与追溯

- [MUST_RUN.md](../MUST_RUN.md)：每次提交、构建前后的必行步骤及错误/根因/方案/复验台账。
- [本次变更记录](变更记录/DOCS-20261128-001.md)、[版本记录](版本记录.md)：改动、验证、回退与正式版本的关系。
- [PR #3 检出一致性修复](变更记录/DOCS-20261128-002.md)：新副本的 checksum 验证与获准合并边界。
- [主题到发布包方案变更](变更记录/DOCS-20261202-001.md)：专家评审、三条试片及逐来源工作流记录。
- [技术方案初审整改](变更记录/DOCS-20261202-002.md)：来源与授权、字幕成片与打包冻结、付费请求对账。
- [技术审批与执行手册交付](变更记录/DOCS-20261202-003.md)：三席复审和独立实施工作单。
- [START_HERE_CODEX](../START_HERE_CODEX.md)、[当前 Phase 1 runbook](../runbook/11_PHASE1_COMPLETION.md)：阅读入口。旧 P0/P1 编号的其他 runbook 按历史兼容用途理解。

运行 `python scripts/check_documentation.py` 检查本索引覆盖、docs 和当前入口的本地 Markdown 目标、标题锚点；联网 URL 不在离线检查范围。

删除判断：未发现可确认绝对无用的文档，全部保留。以后删除必须列出准确路径、依据与替代记录，先经 Jovi 同意。
