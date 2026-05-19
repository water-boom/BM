import numpy as np
import os
from models import WilsonCowanModel, get_sleep_stage_parameters
from solvers import ODESolver
from visualization import (
    plot_time_series,
    plot_phase_plane,
    plot_power_spectrum,
    plot_sleep_stages_comparison
)
import matplotlib
matplotlib.use('Agg')  

def run_sleep_simulation(stage='wake', t_total=1000.0, dt=0.1, save_plots=False, output_dir='results'):
    """运行单个睡眠阶段的模拟
    
    参数:
        stage: 睡眠阶段 ('wake', 'light', 'deep', 'rem')
        t_total: 总模拟时间 (ms)
        dt: 时间步长 (ms)
        save_plots: 是否保存图表
        output_dir: 输出目录
        
    返回:
        (t, y): 时间数组和状态变量数组
    """
    print(f"正在模拟 {stage} 阶段...")
    
    params = get_sleep_stage_parameters(stage)
    model = WilsonCowanModel(params)
    solver = ODESolver(model)
    
    y0 = np.array([0.2, 0.1])
    t, y = solver.solve_long_simulation(y0, t_total, dt)
    
    if save_plots:
        os.makedirs(output_dir, exist_ok=True)
        
        plot_time_series(t, y, title=f'{stage} - 神经活动', 
                        save_path=os.path.join(output_dir, f'{stage}_time_series.png'))
        
        plot_phase_plane(y, title=f'{stage} - 相位平面',
                        save_path=os.path.join(output_dir, f'{stage}_phase_plane.png'))
        
        plot_power_spectrum(t, y, title=f'{stage} - 功率谱密度',
                          save_path=os.path.join(output_dir, f'{stage}_power_spectrum.png'))
        
        print(f"图表已保存到 {output_dir}")
    
    return t, y

def run_all_stages_simulation(t_total=1000.0, dt=0.1, save_plots=True, output_dir='results'):
    """运行所有睡眠阶段的模拟
    
    参数:
        t_total: 每个阶段的总模拟时间 (ms)
        dt: 时间步长 (ms)
        save_plots: 是否保存图表
        output_dir: 输出目录
        
    返回:
        results: 字典，键为睡眠阶段，值为(t, y)元组
    """
    stages = ['wake', 'light', 'deep', 'rem']
    results = {}
    
    for stage in stages:
        t, y = run_sleep_simulation(stage, t_total, dt, save_plots=save_plots, output_dir=output_dir)
        results[stage] = (t, y)
    
    if save_plots:
        os.makedirs(output_dir, exist_ok=True)
        plot_sleep_stages_comparison(results, 
                                   save_path=os.path.join(output_dir, 'sleep_stages_comparison.png'))
    
    return results

