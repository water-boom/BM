import numpy as np

class WilsonCowanModel:
    """Wilson-Cowan神经群体模型
    
    实现兴奋性-抑制性神经元群体的动力学方程
    """
    
    def __init__(self, params=None):
        """初始化模型
        
        参数:
            params: 参数字典，如果为None则使用默认参数
        """
        if params is None:
            from .parameters import get_default_parameters
            params = get_default_parameters()
        
        self.params = params
        
    def sigmoid(self, x, a, theta):
        """Sigmoid响应函数
        
        参数:
            x: 输入
            a: 增益参数
            theta: 阈值参数
            
        返回:
            sigmoid函数值
        """
        return 1.0 / (1.0 + np.exp(-a * (x - theta)))
    
    def derivative(self, t, y):
        """计算微分方程的导数
        
        参数:
            t: 时间
            y: 状态变量 [E, I]
            
        返回:
            导数数组 [dE/dt, dI/dt]
        """
        E, I = y
        p = self.params
        
        input_e = p['w_ee'] * E - p['w_ei'] * I + p['P_e']
        input_i = p['w_ie'] * E - p['w_ii'] * I + p['P_i']
        
        S_e = self.sigmoid(input_e, p['a_e'], p['theta_e'])
        S_i = self.sigmoid(input_i, p['a_i'], p['theta_i'])
        
        dE_dt = (-E + S_e) / p['tau_e']
        dI_dt = (-I + S_i) / p['tau_i']
        
        return np.array([dE_dt, dI_dt])
    
    def nullclines(self, E_range, I_range):
        """计算零倾线 (dE/dt=0, dI/dt=0)
        
        参数:
            E_range: 兴奋性活动的范围 (E_min, E_max, num_points)
            I_range: 抑制性活动的范围 (I_min, I_max, num_points)
            
        返回:
            (E_vals, E_nullcline, I_vals, I_nullcline): 两条零倾线的数据点
        """
        p = self.params
        
        E_vals = np.linspace(*E_range)
        I_vals = np.linspace(*I_range)
        
        # 对于 dE/dt = 0: -E + S_e(w_ee E - w_ei I + P_e) = 0
        # 即: S_e(w_ee E - w_ei I + P_e) = E
        # 计算每个 E 对应的 I 值
        E_nullcline = np.zeros_like(E_vals)
        for i, E in enumerate(E_vals):
            if 0 < E < 1:
                x = (1/p['a_e']) * np.log(E / (1 - E)) + p['theta_e']
                E_nullcline[i] = (p['w_ee'] * E + p['P_e'] - x) / p['w_ei']
            else:
                E_nullcline[i] = np.nan
        
        # 对于 dI/dt = 0: -I + S_i(w_ie E - w_ii I + P_i) = 0
        # 计算每个 I 对应的 E 值
        I_nullcline = np.zeros_like(I_vals)
        for i, I in enumerate(I_vals):
            if 0 < I < 1:
                x = (1/p['a_i']) * np.log(I / (1 - I)) + p['theta_i']
                I_nullcline[i] = (x + p['w_ii'] * I - p['P_i']) / p['w_ie']
            else:
                I_nullcline[i] = np.nan
        
        return E_vals, E_nullcline, I_nullcline, I_vals

