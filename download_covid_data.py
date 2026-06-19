#!/usr/bin/env python3
"""
OWID COVID-19 数据下载工具
下载完整的 Our World in Data COVID-19 数据集
"""

import requests
import os
import sys
from pathlib import Path
from datetime import datetime


def download_covid_data(output_path="owid-covid-data.csv", verbose=True):
    """
    下载 OWID COVID-19 完整数据集
    
    Args:
        output_path (str): 输出文件路径，默认为 "owid-covid-data.csv"
        verbose (bool): 是否打印详细信息
    
    Returns:
        bool: 下载成功返回 True，失败返回 False
    """
    url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
    
    if verbose:
        print(f"🔄 开始下载 OWID COVID-19 数据...")
        print(f"📥 源地址: {url}")
        print(f"💾 保存路径: {output_path}")
    
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir:
            Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # 下载文件
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        
        # 保存文件
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        # 获取文件大小
        file_size = os.path.getsize(output_path)
        file_size_mb = file_size / (1024 * 1024)
        
        if verbose:
            print(f"✅ 下载完成！")
            print(f"📊 文件大小: {file_size_mb:.2f} MB")
            print(f"⏰ 下载时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return True
    
    except requests.exceptions.RequestException as e:
        print(f"❌ 下载失败: {e}", file=sys.stderr)
        return False
    except IOError as e:
        print(f"❌ 文件写入失败: {e}", file=sys.stderr)
        return False


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="下载 OWID COVID-19 完整数据集",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python download_covid_data.py                    # 下载到当前目录
  python download_covid_data.py -o data/covid.csv # 下载到指定路径
  python download_covid_data.py -q                # 静默模式
        """
    )
    
    parser.add_argument(
        '-o', '--output',
        default='owid-covid-data.csv',
        help='输出文件路径 (默认: owid-covid-data.csv)'
    )
    
    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='静默模式，不打印详细信息'
    )
    
    args = parser.parse_args()
    
    success = download_covid_data(args.output, verbose=not args.quiet)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()