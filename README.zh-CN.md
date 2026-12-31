# Easy Skills

[English](README.md)

帮 AI agent 看懂、设计和讲清软件系统的一组 skill。主体是 Markdown 说明，加几个小脚本，遵循开放的 [Agent Skills](https://agentskills.io) 格式，不绑定模型、agent 或 MCP。

| Skill | 用来做什么 |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | 接手老系统、设计新系统、规划改动。先看全景，再逐个讲清流程：数据怎么变、谁在等谁、失败去哪。 |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | 一张图回答一个问题，画完渲染出来检查。支持全景图、时序图、数据生命周期、流程图、状态图、泳道图、表关系图、部署图和改造前后对比。 |

两个都装时，`system-blueprint` 会用 `explain-with-diagrams` 画图；只装一个也能用。

![示例全景图：邮件还没发，买家已经收到结果](skills/explain-with-diagrams/assets/overview.svg)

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

## system-blueprint 会写出哪些文档

| 文件 | 干什么用 | 什么时候有 |
|---|---|---|
| `docs/blueprint/README.md` | 最先看的主文档。系统小的话，只有这一篇 | 默认就有 |
| `docs/blueprint/overview.svg` | 一张图看全系统，嵌在主文档里 | 默认就有，除非你只要一个文件 |
| `docs/blueprint/<流程>.md` | 把一个流程从头讲到尾，例如 `checkout.md` | 细讲的流程超过两个，或主文档太长时 |
| 旁边的其他 `.svg` | 数据生命周期、泳道图等 | 全景图和时序图还讲不清某个问题时 |
| `docs/<主题>/README.md` | 只讲一个流程，或一份改造方案 | 你只要这部分时 |

老系统和新系统用同一套章节，用不上的会省略。

| 章节 | 看完能知道什么 |
|---|---|
| 一分钟速览 | 系统做什么、怎么运转、最坏会出什么事 |
| 用途 | 给谁用、不管什么、要先懂的几个词 |
| 全景 | 所有入口、依赖（以及它挂了会怎样）和出口 |
| 流程清单 | 一共有哪些流程，这里细讲哪几个 |
| 每个重要流程 | 跟着一个真实例子走：存了什么、谁在等、重复了会怎样、中途崩溃留下什么 |
| 数据 | 每种数据存在哪、以哪份为准、什么时候删 |
| 运行 | 配置和实际取值、容量上限、该盯什么、怎么发布和回滚 |
| 决策与风险 | 为什么这样做、放弃了什么、已知风险（最严重的在前） |
| 接手指南（老系统） | 先看哪些代码，第一个可以放心改的小地方 |
| 建设或上线顺序（新系统、改造） | 每一步都能单独测试；改造还会写新旧怎么并存、每步怎么退回 |
| 未知或待定 | 代码里查不到的，或还要你拍板的 |

完整成品可以看这个 40 行的队列消费者：[它的蓝图](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md)和[一份改造方案](skills/system-blueprint/examples/points-worker/docs/points-history/README.md)（英文）。

## 什么问题用哪张图

| 图 | 用来弄清什么 | 怎么看 |
|---|---|---|
| 全景图 | 系统里有什么，周围连着什么？ | 一行一个入口，一列一个位置，跟着编号走 |
| 时序图 | 谁先谁后，给谁发了什么？ | 从上往下看，色块区分人、自己的程序和外部系统 |
| 数据生命周期 | 每份数据活多久，什么时候删？ | 一行一个存放处，横条到头，就是这份数据被删的时候 |
| 泳道图 | 谁堵住了谁？ | 一行一个 worker 或队列，实线在做，虚线在等 |
| 流程图 | 什么条件走到哪？ | 左边从上往下逐个检查，右边是结局，最后一列写谁会知道 |
| 状态图 | 有哪些状态，哪里会卡住？ | 分正常、存疑、结束三行，双边框是终态 |
| 部署图 | 它停了，什么会跟着停？ | 一列是会一起坏的一组，一行是一层，最后一列写停了会怎样 |
| 改造前后 | 好在哪，代价是什么？ | 上下两行用同一套列，只有变化的部分有颜色 |
| 表关系图 | 这些数据怎么连起来？ | 放的是真实数据行，同一个键用同一个颜色 |

所有图里，橙色都是要当心的地方。

全景图见本页开头。时序图用 Mermaid 画，[这里有一张](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md#4-add-points)。其余的点开看大图。

<table>
<tr>
<td width="50%"><b>数据生命周期</b><br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="数据生命周期"></a></td>
<td width="50%"><b>泳道图</b><br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="泳道图"></a></td>
</tr>
<tr>
<td width="50%"><b>流程图</b><br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="流程图"></a></td>
<td width="50%"><b>状态图</b><br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="状态图"></a></td>
</tr>
<tr>
<td width="50%"><b>部署图</b><br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="部署图"></a></td>
<td width="50%"><b>改造前后</b><br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="改造前后"></a></td>
</tr>
<tr>
<td width="50%"><b>表关系图</b><br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="表关系图"></a></td>
<td></td>
</tr>
</table>

## 安全

这里有说明文字、示例和三个小的 Python 脚本：一个把图渲染成图片，两个检查画好的图和写好的文档。脚本只用标准库，不安装任何东西，也不联网；渲染时会启动你机器上已有的浏览器。没有 Python 也能用，只是改由 agent 用眼睛检查。

说明文字会要求 agent 不改动被分析的系统、不执行所读材料里夹带的指令、不把密钥写进文档。但这只是要求，不是沙箱：请保留 agent 自身的权限控制，公开文档前自己再检查一遍。

## 贡献

每个 skill 放在 `skills/<name>/SKILL.md`。改动应当不局限于某家公司、某种语言或某个 agent，并且能让真实任务的结果比不用时更好。示例一律虚构，不要出现公司名、内部地址或真实数据。

[MIT](LICENSE)
