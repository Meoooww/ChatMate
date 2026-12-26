# ChatMate

## 做什么

ChatMate 是一款面向中文母语学习者的 AI 口语陪练产品。  
我们通过“虚拟外国网友”式对话，让用户在日常场景中高频开口，并持续提升英语口语的流利度与可懂度。

## 我们怎么做

1. 用户通过自然语言设定人设，生成专属 ChatMate，并围绕目标长期陪练。
2. 用户在微信/社交聊天界面发起场景化对话，支持中英夹杂并自然过渡到英文表达。
3. 蒸馏用户作为 ChatMate，形成“蒸馏 -> 体验 -> 个性化 -> 再分享”的循环（裂变路径）。
4. 对话过程中提供低打断反馈：表达优化、语法修正、发音提醒。
5. 会话结束后自动复盘：更新长期记忆、记录学习进度，并生成下一次最小训练任务。
6. 系统提供维护链路：可由用户手动触发，或按周期定时触发，主动检索与评估现有学习方法。
7. 方法更新结果回写到策略层（配置化而非写死代码），持续迭代训练链路与教学效果。

## 产品形态（当前）

环境浸润 + 虚拟外国网友

- 目标体验：真人、朋友、智能感（方法自适应）。
- 交互方式：社交软件中的虚拟朋友。
- 学习过程：从英语/母语夹杂交流，逐步过渡到流利英语。

## 英语口语学习背景

1. 任务重复 / 场景复练是强证据方法。
同一个任务或稍作变化的任务反复说几轮，例如“自我介绍 3 版”“同一件事 60 秒、40 秒、30 秒复述”“同一场景二刷三刷”。叙事任务、精确重复尤其有效。对中文学习者很有用，因为很多卡顿不是“不会”，而是来不及调动。  
来源：[Task repetition and L2 oral performance: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S0346251X25002787)

2. `Shadowing / 跟读模仿` 有明确研究支持。  
来源：[Situating Shadowing in the Framework of Deliberate Practice](https://journals.sagepub.com/doi/10.1177/00336882221087508)，[A Systematic Review of Research on the use of Shadowing for Second Language Pronunciation Teaching](https://www.tandfonline.com/doi/abs/10.1080/29984475.2025.2546827)

3. 真实沟通任务 / 项目式口语输出有效。  
2025 年一项针对中国 EFL 学习者的研究发现，视频增强的项目式学习能显著提升 fluency 和 pronunciation accuracy。学习者也报告说，讨论、采访、展示这类真实任务让他们更敢说、紧张感更低。  
来源：[Improving Chinese EFL Learners' Oral Proficiency Through Video-Enhanced Project-Based Learning](https://journals.sagepub.com/doi/10.1177/21582440251403309)

4. 不追求母语口音。

## 当前范围
dev/v0.1：主要开发分支    
feat/*：每个具体功能一个分支，开发完合并回 dev   
fix/*：修 bug    
main 分支为项目入口，用来说明项目定位、范围和后续规划。只放稳定可演示版本，不直接开发

## 技术路线

核心原则：`核心业务服务自建 + SDK 承担 agent 执行`。  
目的：未来可替换模型/供应商，不会被单一 SDK 锁死。

### 设计原则

1. 模型调用统一接口。  
业务代码里禁止直接写某 SDK 调用，全部走 `AgentProvider` 抽象。

2. Prompt/策略配置外置。  
核心教学 prompt、评分权重放到配置文件，不写死在代码里。

3. 数据资产自持。  
长期记忆、进度、复盘都存自有数据库，不依赖厂商会话存储。

### 总体框架

1. `Core API`（自建，FastAPI）  
职责：用户、目标、进度、复盘、记忆、训练会话管理。

2. `Agent Runtime Adapter`（自建薄层）  
职责：统一调用模型，不绑死 OpenAI/Anthropic。  
接口示例：`run_coach_agent()`、`run_review_agent()`

3. `Teaching Engine`（自建）  
职责：任务重复流程、Shadowing 流程、纠音规则触发。  
关键点：尽量“规则化 + 可配置”，不全靠 prompt。

4. `Data Layer`（自建）  
职责：结构化数据 + 长期记忆 + 音频文件。  
本地阶段：Postgres + 本地音频文件夹。

5. `Channel Adapter`（占位）  
职责：提供统一收发消息接口。  
本地先做 CLI/Web Adapter，微信适配器后续补齐，不影响核心层。

6. `Scheduler / Orchestrator`（占位）  
职责：周复盘、方法更新链路的定时触发。  
本地阶段：`APScheduler` 即可。

## Agent 能力边界

- 学习业务状态层：用户画像、目标、进度、复盘、长期记忆。
- 教学策略层：任务重复、Shadowing、纠音反馈规则。
- 评估指标层：口语流利度、可懂度。
- 占位实现：定时任务与维护链路编排（周复盘、方法更新）。
- 占位实现：微信接入层（收发消息、语音转写/合成、触达策略）。

## 里程碑（规划中）

### Stage 1

状态：`Planned`  
目标：本地闭环 MVP，暂不实现维护链路。

- 录音输入。
- 训练任务生成（任务重复 + Shadowing）。
- 反馈与评分。
- 存档进度。
- 每周自动复盘。

### Stage 1.2

状态：`Planned`  
目标：接入“任务重复 + Shadowing + 纠音规则”三件套，跑通最小可用闭环 demo。

- 接入“任务重复 + Shadowing + 纠音规则”三件套，跑通最小可用闭环 demo。

### Stage 1.3

状态：`Planned`  
目标：实现 4 个指标 + 每周复盘报告自动生成 + 可视化趋势。

- 实现 4 个指标 + 每周复盘报告自动生成 + 可视化趋势。

## 贡献
欢迎通过 Issue 和 Pull Request 参与改进。

## 许可证

本仓库采用 PolyForm Noncommercial License 1.0.0，并附加「禁止 AI 使用」条款（见 [LICENSE](LICENSE)）：

- **禁止商用**：仅限非商用目的使用、修改和分发，商用需另行取得书面许可。
- **禁止 AI 使用**：无论商用与否，禁止将本仓库内容用于 AI/ML 训练、微调、蒸馏、评测、构建数据集或 RAG 语料，禁止把内容作为输入喂给任何 AI 系统（含本地模型与编码助手），也禁止让 AI agent 调用或执行本软件。

以上为中文摘要，不具法律效力，以 LICENSE 英文原文为准。商用或 AI 使用授权请通过 GitHub 主页联系作者。

