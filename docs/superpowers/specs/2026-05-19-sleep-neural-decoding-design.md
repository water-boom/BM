# 睡眠神经编解码实验设计文档

## 项目概述
基于微分方程神经动力学方法的睡眠神经编解码实验，采用Wilson-Cowan神经群体模型研究睡眠过程中的神经活动规律。

## 设计目标
- 构建教学演示级别的神经动力学模拟框架
- 实现Wilson-Cowan模型并扩展睡眠调节机制
- 提供丰富的可视化结果展示神经活动

## 技术选型
- **编程语言**: Python 3
- **核心库**: NumPy, SciPy, Matplotlib
- **模型**: Wilson-Cowan神经群体模型
- **求解器**: SciPy ODE求解器

## 系统架构

### 目录结构
```
/workspace/
├── models/
│   ├── wilson_cowan.py    # Wilson-Cowan模型实现
│   └── parameters.py      # 参数配置
├── solvers/
│   └── ode_solver.py      # 数值求解器
├── visualization/
│   └── plots.py           # 可视化工具
├── experiments/
│   └── sleep_simulation.py # 睡眠模拟实验
├── docs/
│   └── superpowers/
│       └── specs/
│           └── 2026-05-19-sleep-neural-decoding-design.md
├── main.py                # 主程序入口
├── requirements.txt       # 项目依赖
└── README.md             # 项目说明
```

### 核心组件

#### 1. 模型层 (models/)
- **Wilson-Cowan模型**: 兴奋性-抑制性神经元群体模型
- **参数配置**: 不同睡眠阶段的参数设置

#### 2. 求解器层 (solvers/)
- **ODE求解器**: 使用SciPy积分器求解微分方程
- **时间序列生成**: 长时间模拟支持

#### 3. 可视化层 (visualization/)
- **时间序列图**: E/I神经元活动随时间变化
- **相图**: 相位平面分析
- **频谱图**: 功率谱密度分析
- **分岔图**: 参数敏感性分析

#### 4. 实验层 (experiments/)
- **睡眠阶段模拟**: 清醒、浅睡、深睡、REM
- **参数扫描实验**: 分岔分析

## 数学模型

### Wilson-Cowan方程
```
τ_e * dE/dt = -E + S_e(w_ee * E - w_ei * I + P_e)
τ_i * dI/dt = -I + S_i(w_ie * E - w_ii * I + P_i)
```

其中：
- E, I: 兴奋性和抑制性群体活动
- S(x) = 1 / (1 + exp(-a(x - θ))): Sigmoid响应函数
- w_ij: 突触连接权重
- τ_e, τ_i: 时间常数
- P_e, P_i: 外部输入
- a: 响应函数增益
- θ: 响应阈值

### 睡眠调节机制
通过调节连接权重、外部输入和时间常数模拟不同睡眠阶段：
- **清醒**: 高频振荡，中等同步
- **浅睡**: 纺锤波出现
- **深睡**: 慢波振荡，高同步
- **REM**: 类清醒状态

## 实现计划
1. 创建项目目录结构
2. 实现Wilson-Cowan模型
3. 实现数值求解器
4. 实现可视化模块
5. 编写睡眠模拟实验
6. 创建主程序入口
7. 测试运行

## 成功标准
- 完整可运行的Python代码
- 生成示例模拟结果图
- 清晰的代码注释
- 文档说明使用方法
