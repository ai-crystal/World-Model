# 术语中英对照

| 中文 | 英文 | 说明 |
|---|---|---|
| 世界模型 | world model | 对环境的动态与观测生成机制的可学习近似 |
| 潜状态 | latent state | 压缩后的、足以预测未来的内部变量 |
| 确定性路径 | deterministic path | RSSM 中由循环单元维护、不含随机性的那一支 |
| 随机潜变量 | stochastic latent | 从先验或后验采样得到的随机变量 |
| 先验 | prior | 只依赖历史与动作的分布，想象时唯一可用 |
| 后验 | posterior | 额外读入当前观测的分布，只在训练时可用 |
| 循环状态空间模型 | recurrent state space model | 把状态拆成确定性路径与随机路径的结构，缩写 RSSM |
| 潜空间超越 | latent overshooting | 要求先验多步推演与后验多步编码对齐的训练项 |
| 表征 | representation | 由数据学到的特征向量或特征图 |
| 推演 | rollout | 用模型逐步预测未来若干步 |
| 想象 | imagination | 在模型内部推演并训练策略的过程 |
| 动作条件 | action-conditioned | 预测以动作为输入条件 |
| λ-回报 | lambda-return | 在自举与蒙特卡洛之间按 $\lambda$ 加权的回报估计 |
| 自举 | bootstrapping | 用价值函数自己的估计充当回报的一部分 |
| 继续头 | continuation head | 预测回合是否继续，与折扣因子分开 |
| 重参数化 | reparameterization | 把采样写成噪声的确定性函数，使梯度可以穿过 |
| 直通估计 | straight-through estimator | 前向取离散值、反向照抄梯度的近似手法 |
| KL 平衡 | KL balancing | 对先验与后验分别施加不同权重并截断对方的梯度 |
| 自由比特 | free bits | 给 KL 设下限，低于下限时不产生梯度 |
| 双热编码 | two-hot encoding | 把连续目标表示成相邻两个桶的加权，兼顾分类与连续 |
| 交叉熵方法 | cross-entropy method | 反复采样、保留精英、重估分布的搜索方法，缩写 CEM |
| 模型预测控制 | model predictive control | 用模型在线优化动作序列，只执行第一步，缩写 MPC |
| 路径积分控制 | model predictive path integral | 按回报的指数权重对全部候选加权平均的规划方法，缩写 MPPI |
| 蒙特卡洛树搜索 | Monte Carlo tree search | 用选择、扩展、评估、回传四步反复模拟的搜索，缩写 MCTS |
| 价值等价 | value equivalence | 只要求预测的奖励与价值一致、不要求重建观测的建模立场 |
| 复合误差 | compounding error | 推演中逐步累积、随步长增长的预测误差 |
| 模型利用 | model exploitation | 策略主动寻找并停留在模型高估区域的行为 |
| 集成 | ensemble | 训练多个模型并用它们的预测分歧度量不确定性 |
| 样本效率 | sample efficiency | 达到给定表现所需的真实交互量 |
| 表征塌缩 | representation collapse | 编码器把所有输入映射到近似同一点 |
| 联合嵌入预测架构 | joint-embedding predictive architecture | 在嵌入空间做预测的自监督框架 |
| 高斯溅射 | Gaussian splatting | 用各向异性高斯体渲染三维场景 |
| 视觉—语言—动作模型 | vision-language-action model | 直接由图像与指令输出动作的模型 |
