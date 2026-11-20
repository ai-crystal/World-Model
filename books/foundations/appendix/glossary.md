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
| 部分可观测马尔可夫决策过程 | partially observable Markov decision process | 状态不可见、只有观测的决策过程 |
| 信念状态 | belief state | 对当前状态的后验分布，可递归更新 |
| 充分统计量 | sufficient statistic | 保留全部预测所需信息的压缩表示 |
| 最大似然估计 | maximum likelihood estimation | 让数据在模型下的概率最大 |
| 异方差 | heteroscedasticity | 噪声方差随输入变化 |
| 校准 | calibration | 模型自报的置信度与实际正确率相符 |
| 证据下界 | evidence lower bound | 对数似然的可优化下界，简称 ELBO |
| 重参数化技巧 | reparameterization trick | 把采样改写成噪声的确定性变换，使梯度可通过 |
| 后验塌缩 | posterior collapse | 变分后验退化为先验，潜变量不再携带输入信息 |
| 摊销推断 | amortized inference | 用网络一次给出后验，而非逐样本优化 |
| 状态空间模型 | state space model | 用线性递推描述序列的一类模型 |
| 选择性扫描 | selective scan | 参数随输入变化的并行递推算法 |
| 教师强制 | teacher forcing | 训练时用真实前缀作为输入 |
| 暴露偏差 | exposure bias | 训练见真实前缀、推理见自身输出造成的分布差 |
| 自回归 | autoregressive | 按链式法则逐位置生成 |
| 生成对抗网络 | generative adversarial network | 用判别器与生成器对抗训练 |
| 模式崩塌 | mode collapse | 生成器只覆盖数据分布的少数峰 |
| 变分自编码器 | variational autoencoder | 用变分下界训练的潜变量自编码器 |
| 扩散模型 | diffusion model | 学习从噪声逐步去噪到数据的生成模型 |
| 流匹配 | flow matching | 学习从噪声到数据的速度场 |
| 整流 | rectified flow | 通过重配对把生成路径拉直 |
| 无分类器引导 | classifier-free guidance | 用条件与无条件预测之差放大条件影响 |
| 潜空间扩散 | latent diffusion | 在压缩表示上做扩散 |
| 对比学习 | contrastive learning | 拉近正样本对、推开负样本的自监督方法 |
| 实例判别 | instance discrimination | 把每个实例当作一个类别的自监督任务 |
| 冗余消除 | redundancy reduction | 通过约束特征各维去相关防止塌缩 |
| 掩码自编码 | masked autoencoding | 遮住部分输入并重建的自监督任务 |
| 自蒸馏 | self-distillation | 学生网络拟合教师网络输出，教师由学生滑动平均得到 |
| 线性探针 | linear probe | 冻结编码器、只训练线性分类器的评测方法 |
| 确定性隐状态 | deterministic latent state | 不带随机性的隐状态 |
| 循环状态空间模型 | recurrent state space model | 在潜空间做滤波的序列模型，简称 RSSM |
| 集成 | ensemble | 多个独立模型共同预测，用分歧估计不确定性 |
| 交叉熵方法 | cross-entropy method | 迭代保留精英样本、收缩采样分布的优化方法 |
| 蒙特卡罗树搜索 | Monte Carlo tree search | 用统计上置信界分配预算的树搜索 |
| 价值等价 | value equivalence | 只要求模型在价值排序上与原系统一致 |
| 峰值信噪比 | peak signal-to-noise ratio | 按逐像素误差计算的图像质量指标 |
| 结构相似度 | structural similarity | 比较亮度、对比度与结构的图像指标 |
| 弗雷歇视频距离 | Fréchet video distance | 在特征空间比较两个视频分布的距离 |
| 期望校准误差 | expected calibration error | 置信度与正确率之差的加权平均 |
