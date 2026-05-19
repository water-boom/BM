import numpy as np

def get_default_parameters():
    """获取Wilson-Cowan模型的默认参数"""
    return {
        'tau_e': 10.0,      
        'tau_i': 10.0,      
        'w_ee': 16.0,       
        'w_ei': 12.0,       
        'w_ie': 15.0,       
        'w_ii': 3.0,        
        'a_e': 1.3,         
        'a_i': 2.0,         
        'theta_e': 4.0,     
        'theta_i': 3.7,     
        'P_e': 1.0,         
        'P_i': 0.0          
    }

def get_sleep_stage_parameters(stage):
    """获取不同睡眠阶段的参数配置
    
    参数:
        stage: 睡眠阶段 ('wake', 'light', 'deep', 'rem')
    
    返回:
        对应阶段的参数字典
    """
    base_params = get_default_parameters()
    
    if stage == 'wake':
        return {
            **base_params,
            'w_ee': 16.0,
            'w_ei': 12.0,
            'w_ie': 15.0,
            'w_ii': 3.0,
            'P_e': 1.25,
            'P_i': 0.0
        }
    elif stage == 'light':
        return {
            **base_params,
            'w_ee': 14.0,
            'w_ei': 14.0,
            'w_ie': 14.0,
            'w_ii': 4.0,
            'P_e': 0.8,
            'P_i': 0.0
        }
    elif stage == 'deep':
        return {
            **base_params,
            'w_ee': 10.0,
            'w_ei': 16.0,
            'w_ie': 12.0,
            'w_ii': 5.0,
            'P_e': 0.3,
            'P_i': 0.0
        }
    elif stage == 'rem':
        return {
            **base_params,
            'w_ee': 17.0,
            'w_ei': 11.0,
            'w_ie': 16.0,
            'w_ii': 2.5,
            'P_e': 1.3,
            'P_i': 0.0
        }
    else:
        raise ValueError(f"未知的睡眠阶段: {stage}")

