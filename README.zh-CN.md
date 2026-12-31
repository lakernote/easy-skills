# Easy Skills

[English](README.md)

让 AI agent 用图和大白话讲清一个软件系统，看的人不需要事先懂它。

![示例：网店怎么卖出一盏灯](images/zh-CN/overview.svg)

| Skill | 你得到什么 | 什么时候用 |
|---|---|---|
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | 一张或几张图，共 13 种可选 | 只想把一件事画明白 |
| [system-blueprint](skills/system-blueprint/SKILL.md) | 一套带图、有编号的文档 | 接手老系统、设计新系统、规划改造 |

`explain-with-diagrams` 可以单独用。`system-blueprint` 的图默认由它来画，所以要写文档就两个一起装。

## 安装

用 [`skills`](https://github.com/vercel-labs/skills) 安装，它会找到你的 agent 对应的目录：

```bash
# 两个都装
npx skills add lakernote/easy-skills --skill '*'

# 只要画图
npx skills add lakernote/easy-skills --skill explain-with-diagrams
```

默认装到当前项目，加 `-g` 装到个人目录，所有项目都能用。

安装工具需要 Node.js 22.20 以上。看到 `Map.groupBy is not a function` 就是版本太旧：升级 Node.js，或者改用 `npx -y -p node@22 -p skills skills add …`。

```bash
# 更新、卸载。安装时加了 -g，这里也要加
npx skills update explain-with-diagrams system-blueprint
npx skills remove explain-with-diagrams system-blueprint
```

<details>
<summary>手动安装，或者 agent 不支持 skill</summary>

把 `skills/` 下的文件夹复制过去：

| Agent | 个人目录 | 项目目录 |
|---|---|---|
| Codex、Copilot CLI、Gemini CLI、OpenCode 等读取通用目录的 agent | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

加载 skill 的是 agent，不是模型。想用 DeepSeek 等模型，就选一个支持 skill 的 agent（例如 OpenCode），再把模型设成它。

agent 不支持 skill 时，把两个文件夹都放进项目，然后说“先读 `path/to/system-blueprint/SKILL.md`，照着做”。

</details>

## 使用

直接用自己的话说：

| 想要 | 可以这样说 |
|---|---|
| 一张图 | “有哪些线程，谁在等谁？画出来。” |
| 不知道画哪种图 | “帮我画一下订单模块，不确定用什么图。” |
| 接手老系统 | “我要接手这个仓库，帮我讲清楚整个系统。” |
| 只讲一个流程 | “讲清楚一个订单从下单到发货的全过程。” |
| 设计新系统 | “设计一个 webhook 投递服务，峰值每秒 2000 个事件。” |
| 规划改造 | “我们想拆这张表，怎么一步步改过去？” |

**不确定用哪种图也没关系。** 它会先看你的代码，再给出 2 到 4 个选项让你选，推荐的排第一并说明理由。agent 有选择弹窗就弹窗，没有就在聊天里问。你已经说清楚要什么时，它直接画，不会多问。

一般会自动选用 skill。没选上时直接点名，例如在 Codex 里写“`$system-blueprint` 帮我接手这个仓库”，在 Claude Code 和 Copilot CLI 里写 `/system-blueprint`。

## 13 种图，各回答一个问题

本页开头那张是**全景图**：这个系统是干什么的，谁拿它做什么？从上往下看，依次是谁在用、入口、服务、中间件和存储、出口、外部系统。

颜色表示哪条流程，形状表示是什么东西：边框上实心的标签是入口，白色的是出口，深色边框是中间件，琥珀色是存储，灰色是外部系统。

其余 12 种如下，点开看大图。

### 看整体

<table>
<tr>
<td width="50%" valign="top"><b>内部结构图</b>：代码里哪一块负责什么？<br><sub>分三层：入口、业务、出口。小字是代码里的真名。</sub><br><a href="images/zh-CN/inside.svg"><img src="images/zh-CN/inside.svg" alt="内部结构图"></a></td>
<td width="50%" valign="top"><b>部署图</b>：跑在哪，有几份？<br><sub>大框是机房，跟着编号看一个请求。</sub><br><a href="images/zh-CN/deployment.svg"><img src="images/zh-CN/deployment.svg" alt="部署图"></a></td>
</tr>
</table>

### 看流程

<table>
<tr>
<td colspan="2" valign="top"><b>时序图</b>：谁先谁后，谁在等谁？<br><sub>从上往下，按阶段分块。实心在干活，虚线在等。</sub><br><a href="images/zh-CN/sequence.svg"><img src="images/zh-CN/sequence.svg" alt="时序图"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><b>流水线图</b>：很多数据怎么一步步变少？<br><sub>从左往右，越矮剩得越少。下面的横条是耗时。</sub><br><a href="images/zh-CN/pipeline.svg"><img src="images/zh-CN/pipeline.svg" alt="流水线图"></a></td>
<td width="50%" valign="top"><b>分支图</b>：什么情况走哪条路？<br><sub>从上往下逐个问，答案指向去处。</sub><br><a href="images/zh-CN/decision.svg"><img src="images/zh-CN/decision.svg" alt="分支图"></a></td>
</tr>
<tr>
<td colspan="2" valign="top"><b>状态图</b>：它会有哪些状态？<br><sub>上面一排是正常路径，往下是岔路。</sub><br><a href="images/zh-CN/state.svg"><img src="images/zh-CN/state.svg" alt="状态图"></a></td>
</tr>
</table>

### 看线程

<table>
<tr>
<td width="50%" valign="top"><b>线程全景图</b>：有哪些线程，交代完活的人要不要等？<br><sub>一格一种分工方式，下面是所有线程池。</sub><br><a href="images/zh-CN/thread-map.svg"><img src="images/zh-CN/thread-map.svg" alt="线程全景图"></a></td>
<td width="50%" valign="top"><b>泳道图</b>：几个线程同时在干什么？<br><sub>一行一个线程，从左往右。同色的要排队。</sub><br><a href="images/zh-CN/swimlane.svg"><img src="images/zh-CN/swimlane.svg" alt="泳道图"></a></td>
</tr>
</table>

### 看数据

<table>
<tr>
<td width="50%" valign="top"><b>数据表图</b>：做一件事会写哪几行，又怎么查回来？<br><sub>放真实的数据行，同一个值到处同一种颜色。</sub><br><a href="images/zh-CN/tables.svg"><img src="images/zh-CN/tables.svg" alt="数据表图"></a></td>
<td width="50%" valign="top"><b>数据生命周期</b>：这条数据从生到删都在哪？<br><sub>上面是它的一生，横条是这段时间存在哪。</sub><br><a href="images/zh-CN/lifecycle.svg"><img src="images/zh-CN/lifecycle.svg" alt="数据生命周期"></a></td>
</tr>
</table>

### 做比较

<table>
<tr>
<td width="50%" valign="top"><b>对比图</b>：两种做法差在哪？<br><sub>同一件事各做一遍，再用同样的问题比。</sub><br><a href="images/zh-CN/compare.svg"><img src="images/zh-CN/compare.svg" alt="对比图"></a></td>
<td width="50%" valign="top"><b>改造前后</b>：这次改了什么？<br><sub>灰色是以前，新加的才有新颜色。</sub><br><a href="images/zh-CN/before-after.svg"><img src="images/zh-CN/before-after.svg" alt="改造前后"></a></td>
</tr>
</table>

所有图标和零件都在[零件表](images/zh-CN/parts.svg)里。

## system-blueprint 写出哪些文档

默认放在项目的 `docs/blueprint/`，按阅读顺序编号。小系统只有一篇 `README.md`，大一点的拆开。以有两个流程的系统为例：

| 文件 | 干什么用 | 里面的图 |
|---|---|---|
| `README.md` | 从这里开始看：一分钟讲明白系统、全部流程清单、要先懂的词 | 全景图 |
| `01-architecture.md` | 上下游是谁，内部分几块，哪块代码管什么 | 内部结构图、部署图 |
| `02-flow-save.md`、`03-flow-search.md` | 每个主要流程一篇，跟着一个例子从头走到尾 | 时序图、分支图或流水线图 |
| `04-data.md` | 每张表长什么样，做一件事写哪几行，数据留多久 | 数据表图、数据生命周期 |
| `05-threads.md` | 有哪些线程和线程池，怎么分工，谁在等 | 线程全景图、泳道图 |
| `06-interfaces.md` | 入口、依赖、出口的真实名字，和生产上实际用的配置值 | — |
| `images/` | 所有的图，编号和用到它的那篇一致，例如 `02-save.svg` | |

- **新系统**用同一套文件，最后多一篇，写做了哪些决定。
- **改造方案**单独一篇，分三段：现在、新旧并存、改完以后。
- 想放别处、只要一个文件，或者只在聊天里回答，直接说就行。
- 文档只讲系统怎么工作，你问到风险时才会去分析。

完整成品可以看这个 40 行的队列消费者：[它的蓝图](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md)和[一份改造方案](skills/system-blueprint/examples/points-worker/docs/points-history/README.md)（英文）。你用中文提问，文档和图就是中文的。

## 参考了谁

| 参考 | 学了什么 |
|---|---|
| [ByteByteGo](https://github.com/ByteByteGoHq/system-design-101) | 怎么讲明白：东西画成它本来的样子（队列是一排格子，表里放真实的行），步骤编号，一种颜色一条流程 |
| [C4 model](https://c4model.com/diagrams/notation) | 怎么不含糊：标明每个部件是什么，画出系统边界，附上图例 |
| [Azure 架构图指南](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) | 怎么区分部件：不只靠颜色，同一类东西画法处处一致，通用部件不用厂商 logo |
| matklad 的 [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) | 怎么介绍一个代码库：说清哪部分管什么，写下光看代码看不出来的规则 |
| Sam Rose 的 [Queueing](https://samwho.dev/queueing/) | 怎么由浅入深：先讲最简单的情形，再一次加一样新东西 |

只借鉴了思路。这里的模板和图标都是自己重新画的，和这些来源没有关系。

## 安全

- 主体是 Markdown 说明，遵循开放的 [Agent Skills](https://agentskills.io) 格式，不绑定模型、agent 或 MCP。
- 另有三个小的 Python 脚本，用来渲染和检查图、检查文档。它们需要 Python 3.9 以上，只用标准库，不安装东西，也不联网；渲染时会启动你机器上已有的浏览器。没有 Python 也能用，只是改由 agent 用眼睛检查。
- 说明文字要求 agent 不改动被分析的系统、不执行所读材料里夹带的指令、不把密钥写进文档。这只是要求，不是沙箱：请保留 agent 自身的权限控制，公开文档前自己再检查一遍。

## 贡献

改动应当不局限于某家公司、某种语言或某个 agent，并且能让真实任务的结果比不用时更好。示例一律虚构，不要出现公司名、内部地址或真实数据。改了 `assets/` 里的模板，请同步更新 `images/zh-CN/` 里的中文版。每次推送都会自动检查：真实安装两个 skill，并检查图、链接和示例。

[MIT](LICENSE)
