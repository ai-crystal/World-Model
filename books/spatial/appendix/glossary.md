# 术语中英对照

| 中文 | 英文 | 说明 |
|---|---|---|
| 世界模型 | world model | 对环境的动态与观测生成机制的可学习近似 |
| 空间智能 | spatial intelligence | 在三维空间中理解结构、生成世界与采取行动的能力 |
| 潜状态 | latent state | 压缩后的、足以预测未来的内部变量 |
| 表征 | representation | 由数据学到的特征向量或特征图 |
| 推演 | rollout | 用模型逐步预测未来若干步 |
| 动作条件 | action-conditioned | 预测以动作为输入条件 |
| 表征塌缩 | representation collapse | 编码器把所有输入映射到近似同一点 |
| 联合嵌入预测架构 | joint-embedding predictive architecture | 在嵌入空间做预测的自监督框架 |
| 模型预测控制 | model predictive control | 用模型在线优化动作序列 |
| 点云 | point cloud | 由三维坐标组成的无序点集合 |
| 体素 | voxel | 规则网格上的三维单元，常用来表示占用 |
| 网格 | mesh | 由顶点与三角面片表示的表面 |
| 隐式场 | implicit field | 用连续函数表示空间中的密度或距离 |
| 高斯溅射 | Gaussian splatting | 用各向异性高斯体渲染三维场景 |
| 点图 | pointmap | 每个像素对应一个三维坐标的图像形式 |
| 前馈重建 | feed-forward reconstruction | 一次前向给出位姿与几何，不做逐场景优化 |
| 仿射不变深度 | affine-invariant depth | 只差一个尺度与偏移的深度预测 |
| 单目深度估计 | monocular depth estimation | 从单张图像估计每个像素的距离 |
| 占用栅格 | occupancy grid | 用格子记录空间是否被占据的表示 |
| 视觉—语言—动作模型 | vision-language-action model | 直接由图像与指令输出动作的模型 |
| 动作块 | action chunk | 一次前向输出的一小段连续动作 |
| 流匹配 | flow matching | 学习从噪声到数据的连续变换的生成方法 |
| 双系统 | dual-system | 慢的语义层与快的动作层分开的结构 |
| 具身推理 | embodied reasoning | 不行动、只回答与行动相关问题的能力 |
| 仿真到真实的差距 | sim2real gap | 仿真训练的策略搬到真机后的性能落差 |
| 域随机化 | domain randomization | 训练时随机化视觉与物理参数以增强鲁棒性 |
| 系统辨识 | system identification | 用真实数据拟合仿真器的参数 |
| 遥操作 | teleoperation | 人通过设备带动机器人采集示范数据 |
| 占用世界模型 | occupancy world model | 在占用空间里预测场景演化的模型 |
