# Easy Skills

[English](README.md)

帮 AI agent 看懂、设计和讲清软件系统的一组 skill。主体是 Markdown 说明，加几个小脚本，遵循开放的 [Agent Skills](https://agentskills.io) 格式，不绑定模型、agent 或 MCP。

| Skill | 用来做什么 |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | 讲清老系统、设计新系统、规划改动。先看全景，再逐个讲流程、数据、线程和配置，以图为主，文字为辅。 |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | 画图给没见过这个系统的人讲明白它怎么工作，画完渲染出来检查。共 13 种图，每种都有模板。 |

两个都装时，`system-blueprint` 会用 `explain-with-diagrams` 画图；只装一个也能用。

![示例全景图：网店怎么卖出一盏灯](skills/explain-with-diagrams/assets/overview.svg)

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
- “讲清楚一个订单从下单到发货的全过程。”
- “设计一个 webhook 投递服务，峰值每秒 2000 个事件。”
- “我们想拆这张表，怎么一步步改过去？”
- “有哪些线程，谁在等谁？画出来。”

一般会自动选用。没选上时直接点名，例如在 Codex 里写 `$system-blueprint 帮我接手这个仓库`。

文档默认放在项目的 `docs/` 下，通常是 `docs/blueprint/`。想放别处、只要一个文件，或者只在聊天里回答，直接说就行。新系统和老系统用同一种文档，也可以只讲其中一个流程。

## system-blueprint 会写出哪些文档

默认放在 `docs/blueprint/`。小系统只有一篇，全在里面；大一点的系统拆成几篇，按阅读顺序编号。以有两个流程的系统为例：

| 文件 | 干什么用 | 里面的图 |
|---|---|---|
| `README.md` | 从这里开始看：一分钟讲明白系统、全部流程清单、要先懂的词 | 全景图 |
| `01-architecture.md` | 上下游是谁，内部分几块，哪块代码管什么 | 内部结构图、部署图 |
| `02-flow-save.md`、`03-flow-search.md` | 每个主要流程一篇，从头讲到尾，跟着一个例子走 | 时序图、分支图或流水线图 |
| `04-data.md` | 每张表长什么样，做一件事写哪几行，数据留多久 | 数据表图、数据生命周期 |
| `05-threads.md` | 有哪些线程和线程池，怎么分工，谁在等 | 线程全景图、泳道图 |
| `06-interfaces.md` | 入口、依赖、出口的真实名字，和生产上实际用的配置值 | — |
| `images/` | 所有的图，编号和用到它的那篇一致，例如 `00-overview.svg`、`02-save.svg` | |

老系统和新系统用同一套文件，新系统最后多一篇，写做了哪些决定。改造方案单独一篇，分三段：现在、新旧并存、改完以后。太短的会合并。

文档只讲系统怎么工作，你问到风险时才会去分析。

完整成品可以看这个 40 行的队列消费者：[它的蓝图](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md)和[一份改造方案](skills/system-blueprint/examples/points-worker/docs/points-history/README.md)（英文）。

## 什么问题用哪张图

| 图 | 回答什么问题 | 怎么看 |
|---|---|---|
| 全景图 | 这个系统是干什么的，谁拿它做什么？ | 从上往下：谁在用、边框上的入口、里面的服务、中间件和存储、出口、外部系统。一种颜色一条流程 |
| 内部结构图 | 代码里哪一块负责什么？ | 分三层：入口、业务、出口。小字是代码里的真名 |
| 时序图 | 谁先谁后，谁在等谁？ | 从上往下，按阶段分块。实心在干活，虚线在等 |
| 流水线图 | 很多数据怎么一步步变少？ | 从左往右，越矮剩得越少，下面的横条是耗时 |
| 线程全景图 | 有哪些线程，交代完活的人要不要等？ | 一格一种分工方式，下面是所有线程池的表 |
| 泳道图 | 几个线程同时在干什么？ | 一行一个线程，从左往右。同色的要排队 |
| 数据表图 | 做一件事会写哪几行，又怎么查回来？ | 放真实数据行，同一个值到处同一种颜色 |
| 数据生命周期 | 这条数据从生到删都在哪？ | 上面是它的一生，下面横条是这段时间存在哪 |
| 状态图 | 它会有哪些状态？ | 上面一排是正常路径，往下是岔路 |
| 分支图 | 什么情况走哪条路？ | 中间从上往下逐个问，答案指向去处 |
| 部署图 | 跑在哪，有几份？ | 大框是机房，跟着编号看一个请求 |
| 对比图 | 两种做法差在哪？ | 同一件事各做一遍，再用同样的问题比 |
| 改造前后 | 这次改了什么？ | 灰色是以前，新加的才有新颜色 |

全景图见本页开头，其余的点开看大图。所有图标和零件都在[这一个文件](skills/explain-with-diagrams/assets/parts.svg)里，可以直接复制。

颜色表示哪条流程，形状表示是什么东西：边框上实心的标签是入口，白色的是出口，深色边框是中间件，琥珀色是存储，灰色是外部系统。

<table>
<tr>
<td width="50%"><b>内部结构图</b><br><a href="skills/explain-with-diagrams/assets/inside.svg"><img src="skills/explain-with-diagrams/assets/inside.svg" alt="内部结构图"></a></td>
<td width="50%"><b>时序图</b><br><a href="skills/explain-with-diagrams/assets/sequence.svg"><img src="skills/explain-with-diagrams/assets/sequence.svg" alt="时序图"></a></td>
</tr>
<tr>
<td width="50%"><b>流水线图</b><br><a href="skills/explain-with-diagrams/assets/pipeline.svg"><img src="skills/explain-with-diagrams/assets/pipeline.svg" alt="流水线图"></a></td>
<td width="50%"><b>线程全景图</b><br><a href="skills/explain-with-diagrams/assets/thread-map.svg"><img src="skills/explain-with-diagrams/assets/thread-map.svg" alt="线程全景图"></a></td>
</tr>
<tr>
<td width="50%"><b>泳道图</b><br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="泳道图"></a></td>
<td width="50%"><b>数据表图</b><br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="数据表图"></a></td>
</tr>
<tr>
<td width="50%"><b>数据生命周期</b><br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="数据生命周期"></a></td>
<td width="50%"><b>状态图</b><br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="状态图"></a></td>
</tr>
<tr>
<td width="50%"><b>分支图</b><br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="分支图"></a></td>
<td width="50%"><b>部署图</b><br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="部署图"></a></td>
</tr>
<tr>
<td width="50%"><b>对比图</b><br><a href="skills/explain-with-diagrams/assets/compare.svg"><img src="skills/explain-with-diagrams/assets/compare.svg" alt="对比图"></a></td>
<td width="50%"><b>改造前后</b><br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="改造前后"></a></td>
</tr>
</table>

## 图参考了谁

| 参考 | 学了什么 |
|---|---|
| [ByteByteGo](https://github.com/ByteByteGoHq/system-design-101) | 怎么讲明白：东西画成它本来的样子（队列是一排格子，表里放真实的行），步骤编号，一种颜色一条流程 |
| [C4 model](https://c4model.com/diagrams/notation) | 怎么不含糊：标明每个部件是什么，画出系统边界，附上图例 |
| [Azure 架构图指南](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) | 怎么区分部件：不只靠颜色，同一类东西画法处处一致，通用部件不用厂商 logo |

只借鉴了思路。这里的模板和图标都是自己重新画的，和这三家没有关系。

## 安全

这里有说明文字、示例和三个小的 Python 脚本：一个把图渲染成图片，两个检查画好的图和写好的文档。脚本只用标准库，不安装任何东西，也不联网；渲染时会启动你机器上已有的浏览器。没有 Python 也能用，只是改由 agent 用眼睛检查。

说明文字会要求 agent 不改动被分析的系统、不执行所读材料里夹带的指令、不把密钥写进文档。但这只是要求，不是沙箱：请保留 agent 自身的权限控制，公开文档前自己再检查一遍。

## 贡献

每个 skill 放在 `skills/<name>/SKILL.md`。改动应当不局限于某家公司、某种语言或某个 agent，并且能让真实任务的结果比不用时更好。示例一律虚构，不要出现公司名、内部地址或真实数据。

[MIT](LICENSE)
