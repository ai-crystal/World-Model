# 术语中英对照

| 中文 | 英文 | 说明 |
|---|---|---|
| 世界模型 | world model | 对环境的动态与观测生成机制的可学习近似 |
| 潜状态 | latent state | 压缩后的、足以预测未来的内部变量 |
| 表征 | representation | 由数据学到的特征向量或特征图 |
| 推演 | rollout | 用模型逐步预测未来若干步 |
| 动作条件 | action-conditioned | 预测以动作为输入条件 |
| 表征塌缩 | representation collapse | 编码器把所有输入映射到近似同一点 |
| 联合嵌入预测架构 | joint-embedding predictive architecture | 在嵌入空间做预测的自监督框架 |
| 模型预测控制 | model predictive control | 用模型在线优化动作序列 |
| 高斯溅射 | Gaussian splatting | 用各向异性高斯体渲染三维场景 |
| 视觉—语言—动作模型 | vision-language-action model | 直接由图像与指令输出动作的模型 |
| 时空分词器 | spatiotemporal tokenizer | 把视频压成潜词元并在空间与时间两个方向下采样的自编码器 |
| 潜变量 | latent variable | 分词器输出的压缩表示，扩散与自回归都在这个空间里工作 |
| 扩散 Transformer | diffusion transformer | 用 Transformer 主干做去噪的扩散模型，缩写 DiT |
| 流匹配 | flow matching | 学习一个从噪声指向数据的速度场，再积分采样 |
| 整流流 | rectified flow | 把生成轨迹尽量拉直的流匹配变体，便于少步采样 |
| 无分类器引导 | classifier-free guidance | 同时算有条件与无条件预测，把两者之差放大 |
| 一致性模型 | consistency model | 要求轨迹上任意点都预测同一终点的少步采样模型 |
| 潜动作 | latent action | 从相邻帧归纳出来的离散动作编号，不需要人工标签 |
| 动作置换 | action permutation | 把两条轨迹的动作互换，用来检查模型是否真的在用动作 |
| 上下文窗口 | context window | 模型一次能看到的最近若干帧，既是记忆也是漂移来源 |
| 暴露偏差 | exposure bias | 训练看真实状态、使用看自己生成状态所导致的失配 |
| 漂移 | drift | 自回归推演中误差累积，画面逐渐偏离合理轨迹 |
| 三维一致性 | 3D consistency | 不同视角的输出对应同一个三维场景 |
| 重投影误差 | reprojection error | 按深度与位姿把一帧投影到另一帧后的位置偏差 |
| 环路一致性 | loop consistency | 沿闭合路径走一圈，比较回到起点时的画面 |
| 占用栅格 | occupancy grid | 把空间切成体素并标注空闲或被占据的三维表示 |
| 场景刚性 | scene rigidity | 交互过程中场景结构保持不变的程度 |
| 物理一致性 | physics consistency | 生成的过程符合物理规律，如碰撞、守恒、遮挡 |
| 世界基础模型 | world foundation model | 在大规模视频上预训练、可后训练到具体物理场景的生成模型 |
| 后训练 | post-training | 在通用基础模型上针对具体领域与条件做微调 |
| 合成数据产线 | synthetic data pipeline | 采集、索引、生成、筛选、训练、失败挖掘组成的环路 |
| 分布偏移 | distribution shift | 生成数据的分布与真实数据不一致，导致下游模型继承偏差 |
| 吞吐 | throughput | 单位时间内处理的样本数，训练时的主要指标 |
| 尾延迟 | tail latency | 高分位延迟，决定交互体验是否稳定 |
| 显存墙 | memory wall | 长序列与高分辨率使激活超出显存，成为硬门槛 |
