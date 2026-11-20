# 世界模型技术

> 一套六册的中文书：**让机器学习世界，然后想象它的下一步**。

从 1960 年代控制论里的"好的调节器必须是系统的模型"，一路讲到 2026 年的空间智能与可交互世界生成。六册共用一套术语与记号，可以按顺序读，也可以从关心的地方切进去。

作者：**Dr. Dezeming**　·　2026 年 · 第一版

> 📖 **在线阅读**：<https://ai-crystal.github.io/World-Models/>
>
> 单册直达：`https://ai-crystal.github.io/World-Models/#/books/intro/chapters/ch01`

![封面](books/intro/images/cover_front.jpg)

## 六册一览

| 册 | 内容 | 章 | 页数 | 在线阅读 | PDF |
|---|---|---|---|---|---|
| **入门册** | 什么是世界模型 · 三种角色 · 六十年三条线索 · 五条路线全景 · 能力与边界 | 10 | 72 | [阅读](books/intro/chapters/ch01.md) | <a href="output/wm-intro.pdf" target="_blank" rel="noopener">下载</a> |
| **基础册** | 状态与马尔可夫性 · 概率预测 · ELBO · 序列建模 · 扩散与流匹配 · 表征学习 · 动力学 · 规划 · 评测 | 10 | 88 | [阅读](books/foundations/chapters/ch01.md) | <a href="output/wm-foundations.pdf" target="_blank" rel="noopener">下载</a> |
| **潜在册** | World Models · PlaNet · Dreamer 三代 · MuZero · EfficientZero · TD-MPC · Transformer 世界模型 · 模型偏差 | 10 | 83 | [阅读](books/latent/chapters/ch01.md) | <a href="output/wm-latent.pdf" target="_blank" rel="noopener">下载</a> |
| **视频册** | 视频生成底座 · Sora · Genie 三代 · 神经游戏引擎 · 驾驶世界模型 · 三维一致性 · Cosmos · 评测 | 10 | 80 | [阅读](books/video/chapters/ch01.md) | <a href="output/wm-video.pdf" target="_blank" rel="noopener">下载</a> |
| **表征册** | 预测像素的代价 · 联合嵌入 · 塌缩 · I-JEPA · V-JEPA 2 · 训练配方 · 从表征到行动 · 柏拉图表征 | 9 | 71 | [阅读](books/jepa/chapters/ch01.md) | <a href="output/wm-jepa.pdf" target="_blank" rel="noopener">下载</a> |
| **空间册** | 空间智能 · 三维表示 · 前馈重建 · 可编辑世界 · 空间推理 · VLA · 机器人世界模型 · 自动驾驶 · 评测 | 10 | 82 | [阅读](books/spatial/chapters/ch01.md) | <a href="output/wm-spatial.pdf" target="_blank" rel="noopener">下载</a> |

共 476 页。PDF 每册都在 4 MB 左右。

## 怎么读

- **完全新手**：从入门册读起，一个下午能读完，再挑一册深入。
- **有机器学习基础**：直接看基础册第 3 章（变分推断）与第 6 章（扩散与流匹配），再看潜在册第 3 章（Dreamer）。
- **只关心视频生成**：视频册第 1 章搭底座，第 3、4 章讲交互，第 8 章讲评测。
- **只关心机器人**：空间册第 2、3 章讲三维，第 6、7 章讲 VLA 与机器人世界模型。
- **想做研究**：表征册第 3 章（塌缩）与第 9 章（表征对齐）是当前争议最集中的地方。

## 这套书的特点

- 公式用 KaTeX 排版，网页上可以直接读，PDF 里可以复制。
- 每张插图都是程序生成的，代码在 `books/code/<册>/chNN/`，可以改参数重画。
- 每个模型不只讲"它怎么工作"，也讲"它在什么情况下会坏"。
- 六册共用一套术语与记号，跨册阅读不用重新适应。

## 仓库结构

```text
index.html  _sidebar.md  _coverpage.md  README.md  .nojekyll
output/                 六册 PDF
books/
  build/                构建脚本、样式、参考文献元数据
  code/figstyle.py      共用绘图风格；books/code/<册>/chNN/ 是各章绘图脚本
  <册>/book.json        书名、副标题、作者、输出文件名、强调色
  <册>/structure.json   章节顺序（唯一来源）
  <册>/chapters/        正文
  <册>/appendix/        术语、时间线、参考文献
  <册>/images/NN/       插图（正文写 ../images/NN/x.png）
```

## 本地构建

需要 Python 3.10 以上、Chrome 或 Edge。Windows 上双击 `build-intro.bat` 只构建入门册，`build.bat` 构建全部六册。

```bash
python books/build/gen_appendix.py      # 生成各册参考文献与时间线
python books/build/build.py --all       # 排版六册
python books/build/build.py --book video --html   # 只出 HTML 预览
python books/build/make_covers.py       # 重新生成封面
```

## 约定

- 向量粗体、矩阵大写粗体、标量斜体；角度默认弧度。
- 公式按章编号，"式 (3.8)" 指第 3 章第 8 个公式。
- 引用用方括号数字，对应各册末尾的参考文献。
- 没有标注来源的性能数字只用于示意，图注里会写明。

## 许可

本书文字与插图采用 **CC BY-NC-SA 4.0**（署名—非商业性使用—相同方式共享）许可发布。书中提及的论文、模型、数据集与产品，版权归各自作者与机构所有。

发现错漏欢迎提交 Issue。
