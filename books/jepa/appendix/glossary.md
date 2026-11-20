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
| 特征预测 | feature prediction | 在嵌入空间预测目标的表征而非像素 |
| 掩码 | masking | 从输入中挖掉一部分，把剩下的当上下文 |
| 管状掩码 | tube masking | 视频里同一位置沿时间轴整体挖掉 |
| 有效秩 | effective rank | 奇异值分布熵的指数，衡量表征实际用掉几维 |
| 互相关矩阵 | cross-correlation matrix | Barlow Twins 用来约束冗余的矩阵 |
| 各向同性 | isotropic | 分布在各个方向上均匀，无优先方向 |
| 滚动时域 | receding horizon | 每次只执行计划的第一步，然后重规划 |
