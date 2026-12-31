# Easy Skills

[English](README.md)

帮 AI agent 看懂、设计和讲清软件系统的一组 skill。主体是 Markdown 说明，加几个小脚本，遵循开放的 [Agent Skills](https://agentskills.io) 格式，不绑定模型、agent 或 MCP。

| Skill | 用来做什么 |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | 接手老系统、设计新系统、规划改动。先看全景，再逐个讲清流程：数据怎么变、谁在等谁、失败去哪。 |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | 一张图回答一个问题，画完渲染出来检查。支持全景图、时序图、数据生命周期、流程图、状态图、泳道图、表关系图、部署图和改造前后对比。 |

两个都装时，`system-blueprint` 会用 `explain-with-diagrams` 画图；只装一个也能用。

![示例全景图：邮件还没发，买家已经收到结果](skills/explain-with-diagrams/assets/overview.svg)

每类图有自己的排法，点开看大图。时序图用 Mermaid。

<table>
<tr>
<td width="50%"><b>数据生命周期</b>：每份数据活多久？<br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="数据生命周期"></a></td>
<td width="50%"><b>泳道图</b>：谁堵住了谁？<br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="泳道图"></a></td>
</tr>
<tr>
<td width="50%"><b>流程图</b>：什么条件走到哪？<br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="流程图"></a></td>
<td width="50%"><b>状态图</b>：哪个状态会卡住？<br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="状态图"></a></td>
</tr>
<tr>
<td width="50%"><b>部署图</b>：它停了，什么会跟着停？<br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="部署图"></a></td>
<td width="50%"><b>改造前后</b>：好在哪，代价是什么？<br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="改造前后"></a></td>
</tr>
<tr>
<td width="50%"><b>表关系图</b>：真实的数据怎么连起来？<br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="表关系图"></a></td>
<td></td>
</tr>
</table>

想看完整成品：一个 40 行的队列消费者，配有[它的蓝图](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md)和[一份改造方案](skills/system-blueprint/examples/points-worker/docs/points-history/README.md)（英文）。

## 安装

用 [`skills`](https://github.com/vercel-labs/skills) 安装，它会找到你的 agent 对应的目录：

```bash
npx skills add lakernote/easy-skills
```

也可以手动复制 `skills/` 下的文件夹：

| Agent | 个人目录 | 项目目录 |
|---|---|---|
| Codex、Copilot CLI、Gemini CLI、OpenCode 等读取通用目录的 agent | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

**DeepSeek 等模型：** 加载 skill 的是 agent，不是模型。选一个支持 skill 的 agent（例如 OpenCode），再把模型设为 DeepSeek。

**agent 不支持 skill：** 把文件夹放进项目，然后说“先读 `path/to/system-blueprint/SKILL.md`，照着做”。

## 使用

直接用自己的话说：

- “我要接手这个仓库，帮我讲清楚整个系统。”
- “讲清楚一个订单从下单到发货的全过程，包括失败怎么办。”
- “设计一个 webhook 投递服务，峰值每秒 2000 个事件。”
- “我们想拆这张表，会影响谁，按什么顺序上线？”
- “队列满的时候，谁在等谁？画出来。”

一般会自动选用。没选上时直接点名，例如在 Codex 里写 `$system-blueprint 帮我接手这个仓库`。

文档默认放在项目的 `docs/` 下，通常是 `docs/blueprint/`。想放别处、只要一个文件，或者只在聊天里回答，直接说就行。新系统和老系统用同一种文档，也可以只讲其中一个流程。

## 安全

这里有说明文字、示例和三个小的 Python 脚本：一个把图渲染成图片，两个检查画好的图和写好的文档。脚本只用标准库，不安装任何东西，也不联网；渲染时会启动你机器上已有的浏览器。没有 Python 也能用，只是改由 agent 用眼睛检查。

说明文字会要求 agent 不改动被分析的系统、不执行所读材料里夹带的指令、不把密钥写进文档。但这只是要求，不是沙箱：请保留 agent 自身的权限控制，公开文档前自己再检查一遍。

## 贡献

每个 skill 放在 `skills/<name>/SKILL.md`。改动应当不局限于某家公司、某种语言或某个 agent，并且能让真实任务的结果比不用时更好。示例一律虚构，不要出现公司名、内部地址或真实数据。

[MIT](LICENSE)
