# MUST RUN：必须执行的提交、构建与故障记录

更新：2026-11-28 · 变更编号：DOCS-20261128-001

所有修改者在开始工作、每次提交和每次构建失败时必须执行本文件。只读调查不要求构建；文档提交只做文档与相关工具检查。维护职责见 [MAINTENANCE](docs/governance/MAINTENANCE.md)，有效经验见 [lessons](tasks/lessons.md)。

## 每次提交必须执行

1. 读取 START_HERE_CODEX.md、PROJECT_STATUS.yaml、AGENTS.md 和当前交接；核对 cwd、Git 根、分支、完整 HEAD 与 dirty 状态。记录本轮范围和停止点，保护他人的未提交修改。
2. 在短期分支工作，一个目标一个 PR。写入 reports/change_requests 的确切变更编号和 tasks/todo 计划。任何写文件动作前按 ponytail 列全 callers、tests、fixtures、config、exports，再取最小完整改动。
3. 创建文件、测试或构建前核对解析后的输出路径；设置进程级 TEMP/TMP 和可配置缓存到获准项目 tmp 或 E:/AI_Tools/Codex/。新下载先进入 E:/Claude_allow/Download/Codex/；不更改系统全局路径，不搬迁应用账号数据。
4. 运行本次改动对应的最小有效验证。发生失败立刻写本文件的错误台账，保留准确错误与日志；修复后先重跑原失败命令。不得删断言、扩大排除或用旧产物假装通过。
5. 同步所有调用点、相对链接、标题锚点和索引。每个提交须有 docs/变更记录/编号.md，包含任务、原因、改动、影响、实际验证与回退；更新 [版本记录](docs/版本记录.md)。没有正式发布就不编造版本、Tag 或部署结果。
6. 明确列出文件暂存，禁止无范围的 git add。核对 git diff --cached --stat 和完整 diff，包含未追踪文件检查；刷新 FILE_MANIFEST.txt 和 SHA256SUMS.txt，再做包身份检查。不要为过检查改 third_party/provenance、旧媒体或历史证据。
7. 执行 git diff --check 和相应验证，失败不得提交为已验证。提交标题用中文“文档（目录） 归类功能与历史文档”等格式；提交正文包含唯一变更编号。提交后核对实际 SHA 与工作区状态，不 amend 已共享历史。
8. 按授权推送短期分支、创建或更新对应 PR。PR 写明中文变更编号、影响和真实验证；核对远端指针。主干合并必须经过独立评审及必过检查，不因本地通过自行合并。
9. 阶段收尾更新 tasks/todo、当前交接及 Hub，区分本地验证、独立审核、媒体人审和产品 Gate。总结跳过项、未验证项和风险；按本轮停止点结束。知识库更新须先取得 Jovi 对项目/分类/目标映射的明确确认。

## 检查选择与命令

文档/链接整理必跑：

```powershell
python scripts/check_documentation.py
python -m pytest tests/docs -q
git diff --check
```

完成明确暂存并刷新清单后，再运行 `python scripts/check_documentation.py --check-package` 核对 Git 跟踪清单与当前 checkout 字节。默认模式不需要暂存，不会写入报告；需要报告时只向获准项目内指定 --report。

### 包校验必须可以从 Git 重新检出

SHA256SUMS.txt 的发布包基准为 Windows、Git core.autocrlf=true、core.eol=crlf，并应用仓库 .gitattributes（third_party/openmontage 和 LICENSE 保持 LF）；不改用户全局 Git 设置。生成时先检查生效的 clean/smudge/process 过滤器，没有验证的过滤器不得静默采用。其他平台或换行设置不承诺具有相同字节。

不能只从当前工作树生成 checksum：Git clean 状态仍可能混有 LF/CRLF。明确暂存后，用 `git -c core.autocrlf=true -c core.eol=crlf checkout-index --all --prefix=项目内全新绝对目录/` 生成独立副本；prefix 必须以 / 结尾且目标不得已有文件。按 FILE_MANIFEST.txt 的全部跟踪路径，对副本实际文件字节生成 checksum，排除 checksum 文件自身；再把相同清单写入副本与待提交源文件。

在该副本执行文档/包检查和既有 checksum-only 检查，保留准确命令、设置、退出码、报告路径、源码/索引身份。索引副本无 .git 时，仅对子进程设置 GIT_DIR 为源仓库 .git、GIT_WORK_TREE 为副本，并先核对 git ls-files 的清单身份；验证后撤销这两个进程变量。测试会创建 Git 仓库时不得继承它们。提交后从固定提交重新生成副本再验，合并提交再核对 tree 是否一致。

已有工作区若只有历史换行不同，保留原文件，不为追求当前包检查 PASS 而批量重写业务/证据文件；明确当前工作区与受控检出副本的验证边界。产品阶段验收仍遵守原门禁。

测试命令执行前设置 TEMP/TMP、pytest basetemp/cache_dir 和 Python 缓存路径到项目 tmp。本次示例路径为 tmp/docs-reorg-20261128；后续任务使用自己的变更编号目录。不得默默回退到 C:/Users、C:/Temp、D:/ 或桌面。

移动文件后同时检查 Markdown 链接、行内路径、配置路径和程序调用；历史快照中带准确 SHA 的旧路径是原始证据，不批量替换。docs 检查器离线验证本地 Markdown 目标/标题和索引覆盖；外部 HTTP URL 需单独说明是否验证。

Python 或视频代码变更按实际影响选择对应 tests/phase1_local、tests/video 等测试；前端变更核对 remotion/package.json 后再选择 typecheck/test:contracts。生产渲染、provider、模型下载和 Formal Gate 都须满足当前阶段与授权，不是每次文档提交的必行命令。

## 每次编译或构建失败必须记录

同一文件维护主台账；原始长日志放项目内 ignored reports/tmp，仅在台账链接其路径和 SHA。先登记 OPEN，再查根因；解决后补充原命令复验和邻近回归，状态改 FIXED 或保留 BLOCKED。不要删除失败历史或抄用旧 PASS。

每一条记录必须包含下列字段，失败即填写，不等修好才记录：

| 字段 | 必填内容 |
|---|---|
| 编号/日期/状态 | 唯一错误编号；OPEN、BLOCKED、FIXED 或历史未复验 |
| 版本与环境 | 完整源码 HEAD、dirty/补丁身份、cwd、平台/工具版本与依赖锁身份 |
| 触发命令与错误 | 完整脱敏命令、退出码、首个有效错误与复现条件 |
| 日志与证据 | 项目内相对路径、日志 SHA-256；不得包含凭据和私密数据 |
| 根因与影响 | 已证实的根因或待验证假设；影响范围 |
| 解决方案 | 具体修改、涉及文件及关联变更编号 |
| 复验 | 重跑原命令的结果、对应源码/补丁身份、必要回归 |
| 未验证与回退 | 未检查的环境/产物、残余风险、回退方法或解除阻塞条件 |

如果台账已有相同错误，先按记录检查适用版本，再补本次复发证据；不能把历史方案当成当前已验证结果。

### DOC-20261128-01：文档索引与链接失效

- 日期/状态：2026-11-28，整理前 OPEN，整理后 FIXED；限本轮离线文档验证。
- 源码基线：df498954848d567cf8ed05295ed232a1d614801e；首次检查时检查器与测试属于本轮未提交改动；cwd 为项目根。
- 命令/结果：python scripts/check_documentation.py --report tmp/docs-reorg-20261128/before-links.json；报告 FAIL（退出码 1），2 处 missing target、14 处 not reachable from docs/README.md。
- 根因：HISTORY_AND_DECISIONS 被放进 archive，但总索引仍链接 docs 根；文件内部 MAINTENANCE 链接失效；历史文件只用行内代码列名，无法通过 Markdown 索引导航。
- 解决：移动有效决定到 governance；更新相对链接；新增历史分类索引和完整作品/安全/集成入口。关联 DOCS-20261128-001。
- 日志：tmp/docs-reorg-20261128/before-links.json、after-links.json；精确日志 SHA 与最终复验结果记入本节的验证回执。
- 回退：通过该变更提交的 revert PR，不 reset/clean 用户树。网络地址、视频生产和历史构建结果未在本次复验。

验证回执：离线检查 PASS，29 份 docs 文档、36 份检查范围内 Markdown、100 个本地目标/锚点，无错误；文档检查器针对性测试 11 passed。原 25 份文档全部保留，八份历史归档与两份作品文案字节未变。报告 SHA-256：before-links.json 为 294234fdca93eccdd9e61e5614ed18843bff3dfa3bc20bcfa0f3b5f191827553，after-links.json 为 850552aba8293ac379d6d56eca972352dcb07677ab94038600b665d94e69da88。执行时源码为本轮 dirty 分支，正式提交通过唯一变更编号追溯，不能冒充已提交源码上的构建运行。

### DOC-20261128-02：混合工作树校验通过，但新检出失败

- 日期/状态：2026-11-28，FIXED（受控新索引副本的实际字节检查通过）；归属 DOCS-20261128-002。固定提交副本复验仍是 PR #3 合并前置条件。
- 身份：be61f1a1c6186062eb9b316a73c57e9677b0cf60，Windows，Git core.autocrlf=true；源工作区 clean。
- 复现：git checkout-index 生成 tmp/pr3-merge-20261128/checkout-before；设置该子进程的 GIT_DIR/GIT_WORK_TREE，再执行 python scripts/check_documentation.py --root 副本绝对路径 --check-package --report 副本/tmp/before-package.json。实际退出码 1，718 项 checksum mismatch，首项 .env.example。
- 已确认根因：当前工作区的 LF/CRLF 与 Git 检出过滤后的字节不同；Git clean 并不证明它们相同。此前按混合工作区生成 SHA256SUMS，只证明本机文件匹配，不证明可重新检出。
- 证据：.env.example 的旧工作区哈希 2d0821d039089a4cbe2e43ad2885fe159e56a8e89604d92a25dec87a764dee53；相同 Git 设置的新检出为 81adde4b3921b7ba91693bbc69d409b1bdf649865cea635249d83b19bd1ffa02。详细失败报告在上述副本 tmp。
- 解决与复验：按本文件“包校验必须可以从 Git 重新检出”生成实际字节 checksum；保留现有业务文件、既有 checksum 检查函数和历史证据。本条关闭状态及固定提交复验以 DOCS-20261128-002 的合并审核回执为准。
- 已实测：checkout-fixed-index 的 30 份 docs、102 个本地链接/锚点、1,877 项清单和 1,876 项 checksum PASS；90_acceptance_gate.checksum_checks 和 p0_gate_prereview.checksum_errors 均零错误；检查器 11 个测试通过。详细报告位于项目 tmp/pr3-merge-20261128，未运行两个脚本的完整 Gate。
- 回退/边界：若新副本仍失败，禁止合并，不改业务 Gate 或删除条目绕过；通过引用该变更编号的 revert PR 回退元数据修复。未运行产品 Gate、provider 或视频构建。

### DOC-20261202-01：主题 CLI 示例缺少 phase1 子命令

- 状态 FIXED。基线 `f710ff2fb2c8666b2ea968157c207d97c74c48d8`，项目根目录，Windows，本轮仅编辑文档。
- 把 `python scripts/factory.py --help` 用作 Phase 1 入口会退出 78，并提示 `scripts/factory.py phase1`。根因是包装器只在收到明确 `phase1` 或 `candidate` 子命令时分派。此错误保护了阶段边界。
- `DOCS-20261202-001` 修正文档为 `python scripts/factory.py phase1 ...`。正确入口及 create-subject、attach-research、run、status 的 `--help` 复验均退出 0。证据 `tmp/topic-plan-20261202/cli-help.json`，SHA-256 `02a3c44f7ba08c5b68dc4070e3987a0041cdeca361c9f99ea346d8a2ca18494f`。仅验证入口和参数，实际生产由 W 包验收。
- 回退跟随该文档变更的 revert。以后公开运行命令先执行只读 `--help`，并保留完整子命令。

### 既有历史错误 E1—E11

来源：df49895 的 MUST_RUN.md（2026-11-07 台账）。以下保留问题与处理思路，本轮未重新调用 provider、TTS、模型、媒体或 worktree 清理验证，状态统一为“历史未复验”。

| 编号 | 错误现象 | 历史根因/解决思路 | 当前执行边界 |
|---|---|---|---|
| E1 | LLM HTTP 200 但 content 为空 | 历史 mimo-v2.5 探针 max_tokens 太小，原记录预算 ≥64；定位 scripts/phase1_mpt_configure.py --verify，曾按 content 或 reasoning_content 判定 | 历史线索未复验；不把 HTTP 200、提高预算或推理字段当成真实内容验收，不重复请求已阻塞 provider |
| E2 | 相对 cd 叠加导致目录错误 | 每条命令使用明确 cwd 或 git -C | 先核对 Git 根，不依赖上次 shell 位置 |
| E3 | Windows Python 不识别 /e/ 路径 | 使用 E:/... 或原生绝对路径 | 不修改用户路径来掩盖环境差异 |
| E4 | git add 提示 ignored | 精确的 ignore 白名单或经审查的单文件强制暂存 | 不宽泛纳入整个 reports、配置或秘密文件 |
| E5 | TTS voice 带 -Female 后缀无效 | 历史错误 Invalid voice 'zh-CN-XiaoxiaoNeural-Female'；直接 edge_tts 曾用 zh-CN-XiaoxiaoNeural，MPT 用 parse_voice_name() 转换 | 使用实际版本适配器合同；历史 edge-tts 7.x 线索未复验，本次不重新生成音频 |
| E6 | LF/CRLF 警告 | Windows 换行转换 | 不擅改全局 core.autocrlf；包 checksum 按实际 checkout 字节核对 |
| E7 | Whisper 首次运行下载大模型 | 历史 MPT 默认 model_size=large-v3，曾下载约 3GB；旧方案曾固定 small | 旧版本/体积/方案未复验；只用获准缓存，缺失则阻塞，不自动下载或改规格绕过授权 |
| E8 | 关键帧文字残影 | H.264 fast seek 可能造成假残影 | 对授权媒体使用顺序解码或 direct still；保留原证据 |
| E9 | 旁白继续、画面静止 | 固定等分而未消费真实 timing；历史以单一 timing manifest 驱动场景、VoiceOver、字幕，30 FPS 下漂移超过 1 帧失败关闭 | 历史条件未复验，按当前 Job/manifest/身份合同核对，不能仅靠肉眼或时长声明 |
| E10 | 剪映看不到 E 盘草稿 | 旧记录应用只枚举 C 盘 projects root，曾用 C→E junction 索引且媒体不复制到 C 盘 | 历史路径未复验；先核对既有 junction 和目标，不自动移动账户数据或清理链接 |
| E11 | worktree 显示 prunable | 目录与 Git 登记不同步 | 先只读核对引用；无明确授权不删除目录或清理登记 |

历史环境版本不是永久事实。开始构建时用实际 Get-Command、版本输出、锁文件和当前项目合同核对，不能按旧“shell 固定为 Git Bash”推断当前环境。
