#!/usr/bin/env python3
"""
基于微分方程神经动力学方法的睡眠神经编解码实验

使用Wilson-Cowan模型模拟不同睡眠阶段的神经活动
"""

import argparse
import sys
from experiments import run_sleep_simulation, run_all_stages_simulation

def main():
    parser = argparse.ArgumentParser(
        description='睡眠神经动力学模拟实验',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  %(prog)s                    # 运行所有睡眠阶段的模拟
  %(prog)s --stage wake       # 仅模拟清醒阶段
  %(prog)s --time 2000        # 模拟2000ms
        '''
    )
    
    parser.add_argument('--stage', type=str, choices=['wake', 'light', 'deep', 'rem', 'all'],
                       default='all', help='要模拟的睡眠阶段 (默认: all)')
    parser.add_argument('--time', type=float, default=1000.0,
                       help='模拟总时间(ms) (默认: 1000)')
    parser.add_argument('--dt', type=float, default=0.1,
                       help='时间步长(ms) (默认: 0.1)')
    parser.add_argument('--output', type=str, default='results',
                       help='输出目录 (默认: results)')
    parser.add_argument('--no-plots', action='store_true',
                       help='不保存图表')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("睡眠神经编解码实验")
    print("基于Wilson-Cowan神经动力学模型")
    print("=" * 60)
    
    save_plots = not args.no_plots
    
    try:
        if args.stage == 'all':
            print(f"\n运行所有睡眠阶段的模拟...")
            print(f"模拟时间: {args.time} ms")
            print(f"时间步长: {args.dt} ms")
            
            results = run_all_stages_simulation(
                t_total=args.time,
                dt=args.dt,
                save_plots=save_plots,
                output_dir=args.output
            )
            
            print("\n" + "=" * 60)
            print("所有阶段模拟完成!")
            print(f"结果已保存到: {args.output}/")
            print("=" * 60)
            
        else:
            print(f"\n模拟 {args.stage} 阶段...")
            print(f"模拟时间: {args.time} ms")
            print(f"时间步长: {args.dt} ms")
            
            t, y = run_sleep_simulation(
                stage=args.stage,
                t_total=args.time,
                dt=args.dt,
                save_plots=save_plots,
                output_dir=args.output
            )
            
            print("\n" + "=" * 60)
            print(f"{args.stage} 阶段模拟完成!")
            print(f"结果已保存到: {args.output}/")
            print("=" * 60)
    
    except Exception as e:
        print(f"\n错误: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()

