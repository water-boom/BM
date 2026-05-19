import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch

def plot_time_series(t, y, title='神经活动时间序列', save_path=None):
    """绘制时间序列图
    
    参数:
        t: 时间数组
        y: 状态变量数组 [E, I]
        title: 图表标题
        save_path: 保存路径，如果为None则不保存
    """
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.plot(t, y[0], label='兴奋性 (E)', color='red', linewidth=1.5)
    plt.plot(t, y[1], label='抑制性 (I)', color='blue', linewidth=1.5)
    plt.xlabel('时间 (ms)')
    plt.ylabel('活动强度')
    plt.title(title)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 2, 2)
    plt.plot(t, y[0] - y[1], label='E-I', color='purple', linewidth=1.5)
    plt.xlabel('时间 (ms)')
    plt.ylabel('净活动 (E-I)')
    plt.title('净神经活动')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    
    return plt.gcf()

def plot_phase_plane(y, title='相位平面', save_path=None):
    """绘制相位平面图
    
    参数:
        y: 状态变量数组 [E, I]
        title: 图表标题
        save_path: 保存路径
    """
    plt.figure(figsize=(8, 6))
    plt.plot(y[0], y[1], linewidth=1.5, color='blue', alpha=0.7)
    plt.xlabel('兴奋性 (E)')
    plt.ylabel('抑制性 (I)')
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    
    return plt.gcf()

def plot_power_spectrum(t, y, title='功率谱密度', save_path=None):
    """绘制功率谱密度图
    
    参数:
        t: 时间数组
        y: 状态变量数组 [E, I]
        title: 图表标题
        save_path: 保存路径
    """
    dt = t[1] - t[0]
    fs = 1.0 / dt
    
    freqs_e, psd_e = welch(y[0], fs=fs, nperseg=min(256, len(t)//4))
    freqs_i, psd_i = welch(y[1], fs=fs, nperseg=min(256, len(t)//4))
    
    plt.figure(figsize=(10, 5))
    plt.semilogy(freqs_e * 1000, psd_e, label='兴奋性 (E)', color='red', linewidth=1.5)
    plt.semilogy(freqs_i * 1000, psd_i, label='抑制性 (I)', color='blue', linewidth=1.5)
    plt.xlabel('频率 (Hz)')
    plt.ylabel('功率谱密度')
    plt.title(title)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 50)
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    
    return plt.gcf()

def plot_sleep_stages_comparison(results, save_path=None):
    """绘制不同睡眠阶段的对比图
    
    参数:
        results: 字典，键为睡眠阶段，值为(t, y)元组
        save_path: 保存路径
    """
    stages = list(results.keys())
    n_stages = len(stages)
    
    fig, axes = plt.subplots(n_stages, 3, figsize=(15, 4 * n_stages))
    
    for i, stage in enumerate(stages):
        t, y = results[stage]
        
        axes[i, 0].plot(t, y[0], 'r', label='E', linewidth=1)
        axes[i, 0].plot(t, y[1], 'b', label='I', linewidth=1)
        axes[i, 0].set_ylabel('活动强度')
        axes[i, 0].set_title(f'{stage} - 时间序列')
        axes[i, 0].legend()
        axes[i, 0].grid(True, alpha=0.3)
        
        axes[i, 1].plot(y[0], y[1], 'g', linewidth=1, alpha=0.7)
        axes[i, 1].set_xlabel('E')
        axes[i, 1].set_ylabel('I')
        axes[i, 1].set_title(f'{stage} - 相位平面')
        axes[i, 1].grid(True, alpha=0.3)
        
        dt = t[1] - t[0]
        fs = 1.0 / dt
        freqs, psd = welch(y[0] - y[1], fs=fs, nperseg=min(256, len(t)//4))
        axes[i, 2].semilogy(freqs * 1000, psd, 'purple', linewidth=1.5)
        axes[i, 2].set_xlabel('频率 (Hz)')
        axes[i, 2].set_title(f'{stage} - 功率谱')
        axes[i, 2].grid(True, alpha=0.3)
        axes[i, 2].set_xlim(0, 50)
    
    axes[-1, 0].set_xlabel('时间 (ms)')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    
    return fig

