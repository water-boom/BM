import numpy as np
from scipy.integrate import solve_ivp

class ODESolver:
    """常微分方程求解器
    
    用于求解Wilson-Cowan模型的动力学方程
    """
    
    def __init__(self, model):
        """初始化求解器
        
        参数:
            model: WilsonCowanModel实例
        """
        self.model = model
        
    def solve(self, y0, t_span, t_eval=None, method='RK45'):
        """求解微分方程
        
        参数:
            y0: 初始条件 [E0, I0]
            t_span: 时间范围 (t_start, t_end)
            t_eval: 需要计算的时间点数组，如果为None则自动选择
            method: 求解方法，默认为'RK45'
            
        返回:
            求解结果对象，包含t和y属性
        """
        solution = solve_ivp(
            fun=self.model.derivative,
            t_span=t_span,
            y0=y0,
            t_eval=t_eval,
            method=method,
            dense_output=True
        )
        return solution
    
    def solve_long_simulation(self, y0, t_total, dt=0.1):
        """长时间模拟
        
        参数:
            y0: 初始条件 [E0, I0]
            t_total: 总模拟时间
            dt: 时间步长
            
        返回:
            (t, y): 时间数组和状态变量数组
        """
        t_eval = np.arange(0, t_total, dt)
        solution = self.solve(y0, (0, t_total), t_eval=t_eval)
        return solution.t, solution.y

