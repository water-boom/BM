# 睡眠神经编解码实验

基于微分方程神经动力学方法的睡眠神经编解码实验，使用 Wilson-Cowan 模型模拟不同睡眠阶段的神经活动。

## 项目结构

```
.
├── models/              # 神经动力学模型
│   ├── wilson_cowan.py  # Wilson-Cowan 模型实现
│   └── parameters.py    # 参数配置
├── solvers/             # 微分方程求解器
│   └── ode_solver.py    # ODE 求解器
├── visualization/       # 可视化模块
│   └── plots.py         # 绘图函数
├── experiments/         # 实验脚本
│   └── sleep_simulation.py  # 睡眠模拟实验
├── docs/                # 文档
├── main.py              # 主程序入口
├── requirements.txt     # 项目依赖
└── README.md           # 项目说明
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 运行所有睡眠阶段的模拟

```bash
python main.py
```

### 模拟特定睡眠阶段

```bash
python main.py --stage wake    # 清醒阶段
python main.py --stage light   # 浅睡阶段
python main.py --stage deep    # 深睡阶段
python main.py --stage rem     # REM 睡眠阶段
```

### 自定义模拟参数

```bash
python main.py --time 2000 --dt 0.05  # 模拟2000ms，步长0.05ms
```

### 查看帮助

```bash
python main.py --help
```

## 模型说明

### Wilson-Cowan 方程

本项目使用 Wilson-Cowan 神经群体模型，描述兴奋性 (E) 和抑制性 (I) 神经元群体的相互作用：

```
τ_e * dE/dt = -E + S_e(w_ee * E - w_ei * I + P_e)
τ_i * dI/dt = -I + S_i(w_ie * E - w_ii * I + P_i)
```

其中：
- E, I: 兴奋性和抑制性群体活动
- S(x): Sigmoid 响应函数
- w_ij: 突触连接权重
- τ_e, τ_i: 时间常数
- P_e, P_i: 外部输入

### 睡眠阶段

通过调节模型参数模拟不同睡眠阶段的神经活动特征：
- **清醒 (Wake)**: 高频振荡
- **浅睡 (Light Sleep)**: 睡眠纺锤波
- **深睡 (Deep Sleep)**: 慢波振荡
- **REM 睡眠**: 类清醒状态

## 输出结果

运行程序后，结果将保存在 `results/` 目录中，包含：
- 时间序列图
- 相位平面图
- 功率谱密度图
- 各睡眠阶段对比图

## 参考文献

- Wilson, H. R., & Cowan, J. D. (1972). Excitatory and inhibitory interactions in localized populations of model neurons. Biophysical Journal, 12(1), 1-24.
