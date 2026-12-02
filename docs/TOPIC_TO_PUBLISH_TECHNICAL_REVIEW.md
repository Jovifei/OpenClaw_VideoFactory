# 主题到发布包技术方案的独立审核

日期 2026-12-02。初审对象为 PR #4 的固定提交 `ea25415bab83970b9c1da6a8fa4b203159409600`，对应[技术方案](TOPIC_TO_PUBLISH_EXECUTION_PLAN.md)和[借鉴矩阵](integrations/OPEN_SOURCE_SKILL_MATRIX.md)。参与前一轮方案讨论的 Agent 不计入此次独立审核。

| 独立席位 | 初审 | 阻塞项 |
|---|---|---|
| `gate_architecture`，架构与兼容 | CHANGES_REQUIRED | T1、T3 |
| `gate_quality`，视频质量与发布包 | CHANGES_REQUIRED | T3。另建议包内容及审阅状态一起冻结 |
| `gate_release`，授权、预算与发布 | CHANGES_REQUIRED | T2、T4 |

| 编号 | 原方案问题和证据 | 修订及复审判据 |
|---|---|---|
| **T1 来源合同** | 初稿 W1 承诺兼容项目本地资料。现有 [研究 v1](../schemas/video/phase1_research_brief.schema.json) 要至少两个 URL，[校验器](../src/factory/phase1_topic.py) 限 HTTP/HTTPS，本地规格、原理图和 SHA 表达不了。 | 新增明确的 v2 设计，保留 v1 读取与校验。本地路径、权利、文件 SHA 和证据定位都校验；三个试片各有事实证据要求。 |
| **T2 逐任务研究授权** | [当前阶段](../PROJECT_STATUS.yaml) 要求已有公开研究授权，初稿未定义怎么判定单个 Job 在授权范围内。 | 每任务固定有效授权快照，默认本地。越范围、过期、撤回、外传和提示注入均有阻塞/负例。事先批准的匹配范围可支持 1 次输入。 |
| **T3 最终视频与发布包** | 初稿未选字幕合成层；[现有交付](../src/factory/phase1_subject_delivery.py) 是无烧录预览、SRT 和剪映字幕轨。直接交接可能发出无字幕视频。 | FFmpeg 从确定性母版烧录一次、留 SRT、验中文与 cue，最终 MP4 SHA 贯穿下游。并发打包、包内容篡改、撤回和新导出 SHA 重新审核都有设计判据。 |
| **T4 付费请求对账** | 初稿只写有限重试，已受理但本地无任务 ID 时可能重复提交和扣费。 | 发前落请求记录和预算预留，响应丢失为 UNKNOWN。已有任务只查询，能证明未受理或供应商支持同键幂等才重试；取消或迟到不能覆盖新 attempt，无付费回退保留对账。 |

技术关卡只有三位独立审阅员对同一修订 commit 都明确 PASS 才开启详细执行设计。纯讨论、初审未发现某方向问题或链接测试不替代通过回执。媒体质量、供应商资格和 Phase 1 正式门禁按各自标准另验。
