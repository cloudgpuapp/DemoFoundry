# DemoFoundry

**一组 agent skill：把你的产品界面重建成代码，再把每个卖点做成一集带旁白的教程视频。**

[English](README.md) · 支持 Claude Code 和 Codex · 基于 [HyperFrames](https://github.com/heygen-com/hyperframes) · Apache-2.0

<p align="center">
  <img src=".github/assets/orchard-command-palette.gif" alt="Orchard 第一集：用命令面板移动卡片" width="720">
</p>

<p align="center"><sub>Orchard 示例第一集（33 秒）。每一帧都由代码生成：没有录屏，也没用剪辑软件。<a href="https://github.com/Shuqin4712/DemoFoundry/releases/tag/v0.1.0">看带声音的完整成片</a>。</sub></p>

## 为什么不直接录屏？

录屏得到的是冻结的像素：产品一改版就得重录，录不到的状态也进不了片子。DemoFoundry 把界面一次性重建成组件，视频就成了一段可以重新运行的程序。

| | 素材 | 记住你的产品 | 能真的操作界面 | 改版之后 |
| --- | --- | --- | --- | --- |
| 录屏工具 + 配音 | 录屏 | 否 | 只有录的时候点过的 | 重录 |
| 一次性的 agent 视频 skill | 截图当图片贴 | 否 | 否 | 从头再做 |
| 输入网址出宣传片 | 网页截图 | 否 | 否 | 从头再做 |
| **DemoFoundry** | 重建成代码 | 是，存在产品包里 | 是，光标和打字按界面计算 | 改组件，重新生成 |

因为界面是代码，DemoFoundry 还能：

- **按几何取景。** 每个组件的位置和大小都已知，引擎直接算出每个镜头：居中、在成片尺寸下看得清、不裁切。
- **事件挂在词上。** 点击、打字、高亮落在旁白里对应的那个词上。重新配音，画面自动跟着对齐。
- **摆出录不到的画面。** 空状态、报错状态、40 张卡片的看板、改版前后对比。
- **整个系列保持一致。** 外观、片头、片尾和转场，每个产品只写一次。

## 安装

对你的 agent 说：

> 把 https://github.com/Shuqin4712/DemoFoundry 的 DemoFoundry skill 装到这个项目里。

或者在产品仓库里自己运行：

```bash
npx skills add Shuqin4712/DemoFoundry --skill '*'
```

**需要：** Node 22+、[uv](https://docs.astral.sh/uv/)、ffmpeg。Python 由 uv 提供；HyperFrames 和它用的无头 Chrome 在第一次使用时自动下载。本地配音用 [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M)，第一次需下载约 354 MB，agent 会先告诉你。

skill 装在项目级，每个产品仓库锁定自己的引擎版本。

## 怎么用

在产品仓库里说：

> 给这个产品做一集教程。

agent 会建一个 `demofoundry/` 目录、检查工具（`df doctor`），然后先要了解产品需要的材料：录屏、截图、Figma 链接、源码，或者一个它可以打开的网址。动手之前，它会把卖点写进 `kit/PRODUCT.md`。

每一集由你选模式：

- **卡点审阅（默认）。** agent 在三处停下来等你确认：讲稿、配音、成片。第一集多一处：系列的视觉定调。
- **Auto。** 「直接做吧」。agent 从素材一路做到渲染好的成片和预览，只在不得不停时停下：某个卖点没有来源、组件过不了质检、某项检查过不去。

两种模式下，发布都要等你点头。之后直接用大白话提意见（「这里放慢」「进设置页时换成 3D 转场」），agent 改生成器再重新渲染。

## 产出

每一集最后落在 `episodes/<NN>-<slug>/publish/`：

| 文件 | 内容 |
| --- | --- |
| `<episode>.mp4` | 成片，1080p |
| `<episode>.srt` | 字幕，和画面用同一份逐词时间 |
| `<episode>-cover.png` | 按你的产品设计的封面 |
| `<episode>-clip.mp4` / `.gif` | 最精彩的一段，用于社媒和 README |
| `copy.md` | 标题、简介、章节、标签 |

旁边保留着 HyperFrames 工程和这一集的 `gen.py`，成片随时可改。

## 原理

```
你的产品 ──► 产品包 ──► 系列 ──► 每个卖点一集
            （建一次）  （定一次）  （每集只写新的部分）
```

1. **产品包**（`demofoundry/kit/`）。产品是做什么的、有哪些卖点（`PRODUCT.md`），以及重建成带作用域的 HTML/CSS 组件的界面。每个组件都要过质检页，和证据比对；证据允许时精确到 ±0.3 px。
2. **系列**（`kit/series.py`）。这个产品所有片子共用的东西：从产品自己的设计 token 推出的外观、取景规则、片头片尾、一小组有名字的转场。
3. **一集**（`episodes/NN-slug/`）。一个卖点。讲稿按教学顺序写（问题 → 为什么用这个功能 → 最少步骤 → 得到什么 → 接下来拿它干什么），每一步都写明为什么；旁白逐词对齐；`gen.py` 在系列上组合产品包里的组件，输出 HyperFrames 合成。

渲染之前，`hyperframes check` 和 `df audit` 会检查：画面停滞、旁白空档、元素重叠、镜头偏心或字太小、该落在某个词上的事件没落上。

## 示例

[`skills/demofoundry/examples/orchard/`](skills/demofoundry/examples/orchard/) 是虚构项目管理工具 Orchard 的完整产品包，带两集成片：

| 集 | 卖点 | 时长 |
| --- | --- | --- |
| [01 · 命令面板](skills/demofoundry/examples/orchard/demofoundry/episodes/01-command-palette/) | 不碰鼠标也能移动任意卡片 | 33 秒 |
| [02 · 自动化](skills/demofoundry/examples/orchard/demofoundry/episodes/02-automations/) | 一条规则，评审自动开始 | 36 秒 |

agent 在建你的产品包之前会先读它。学的是做法，不是外观：每个产品都有自己的样子。

## 四个 skill

| skill | 做什么 |
| --- | --- |
| `demofoundry` | 入口。初始化工作室、检查工具、分派所有请求，引擎也在这里。你只需要和它说话。 |
| `demofoundry-kit` | 理解产品、收集来源、把界面重建成过了质检的组件、设计系列。 |
| `demofoundry-episode` | 做一集：讲稿、配音、画面、审阅、发布。 |
| `demofoundry-audio` | 旁白（你自己录的、Kokoro、ElevenLabs、HeyGen）、有授权的音乐、界面音效。 |

## 限制

- **目前只做带旁白的教程。** 无声的操作示意、仿真界面截图、跟音乐走的宣传片在计划中。
- **旁白以英文为主。** 中文可用，属实验性质。
- **重建需要 agent 花时间。** 一个产品的第一集最慢，因为产品包是边做边建的；之后各集复用。
- **还原精度取决于证据。** 只有录屏时，尺寸会标为「未精确测量」，agent 会告诉你是哪些组件。
- **默认不加音乐。** agent 绝不使用来源不明的音乐。给一首有授权的曲子，否则片子只有界面音效。
- **跟随 HyperFrames 最新版。** 上游改动可能导致渲染出错；CI 每周用最新版跑一遍示例。
- **在 macOS 和 Windows 上测试过。** Linux 理论上可用，但未测试。

## 参与贡献

欢迎提 issue 和 pull request，见 [CONTRIBUTING.md](CONTRIBUTING.md)。报 bug 请附上 `df doctor` 的输出。安全问题见 [SECURITY.md](SECURITY.md)。

## 许可与致谢

Apache-2.0，见 [LICENSE](LICENSE)。

DemoFoundry 架在 HeyGen 的 [HyperFrames](https://github.com/heygen-com/hyperframes)（Apache-2.0）上：HyperFrames 把 HTML 合成渲染成视频，DemoFoundry 负责为一个产品持续地生产这些合成。

**第三方内容**

- **DM Sans**（SIL Open Font License 1.1），随 Orchard 示例分发。许可见 [`OFL.txt`](skills/demofoundry/examples/orchard/demofoundry/kit/theme/fonts/OFL.txt)。
- **Kokoro-82M**（Apache-2.0）配音模型。本仓库不分发，第一次使用时下载到你的电脑上。Orchard 的旁白就是用它生成的。
- **HyperFrames**、它的上游 skill 和无头 Chrome 在运行时由 `npx` 获取，各自适用其许可。
