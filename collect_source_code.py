#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
                    高中教育数据分析系统 - 源代码收集脚本
===============================================================================
功能：
    1. 遍历后端Python项目和前端Vue项目的目录
    2. 收集 .py、.vue、.js、.sql 源码文件
    3. 跳过 node_modules、target、dist、venv 等目录
    4. 合并成一个文本文件，每个文件前标注路径
    5. 处理中文乱码，输出总行数

使用方法：
    1. 修改脚本中的 PROJECT_ROOT 变量为你的项目根目录
    2. 运行：python collect_source_code.py
    3. 输出文件：all_source_code.txt
===============================================================================
"""

import os
import sys

# ==================== 配置参数 ====================
# 修改这里为你的项目根目录路径
PROJECT_ROOT = r"E:\bishe"  # Windows 路径格式

# 需要收集的文件扩展名
TARGET_EXTENSIONS = ('.py', '.vue', '.js', '.sql')

# 需要跳过的目录名
SKIP_DIRS = {
    'node_modules',
    'target',
    'dist',
    'venv',
    '.git',
    '__pycache__',
    '.idea',
    '.vscode',
    'build',
    'coverage'
}

# 输出文件名
OUTPUT_FILE = 'all_source_code.txt'

# ==================== 核心函数 ====================

def should_skip_directory(dirname):
    """判断是否需要跳过该目录"""
    return dirname in SKIP_DIRS or dirname.startswith('.') or dirname.startswith('_')

def should_include_file(filename):
    """判断是否需要包含该文件"""
    return filename.endswith(TARGET_EXTENSIONS) and not filename.startswith('.')

def read_file_content(filepath):
    """读取文件内容，处理中文编码"""
    encodings = ['utf-8', 'utf-8-sig', 'gbk', 'gb2312', 'gb18030']
    
    for encoding in encodings:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                return f.read()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
    
    print(f"警告：无法读取文件 {filepath}，已跳过")
    return None

def collect_source_files(root_dir):
    """收集所有源文件"""
    source_files = []
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # 过滤需要跳过的目录
        dirnames[:] = [d for d in dirnames if not should_skip_directory(d)]
        
        for filename in filenames:
            if should_include_file(filename):
                full_path = os.path.join(dirpath, filename)
                source_files.append(full_path)
    
    return sorted(source_files)

def main():
    """主函数"""
    print("=" * 70)
    print("         高中教育数据分析系统 - 源代码收集脚本")
    print("=" * 70)
    
    # 检查项目路径是否存在
    if not os.path.exists(PROJECT_ROOT):
        print(f"错误：项目路径不存在: {PROJECT_ROOT}")
        print("请修改脚本中的 PROJECT_ROOT 变量为正确的路径")
        sys.exit(1)
    
    print(f"项目根目录: {PROJECT_ROOT}")
    print("正在收集源文件...")
    
    # 收集源文件
    source_files = collect_source_files(PROJECT_ROOT)
    
    if not source_files:
        print("未找到任何源文件")
        sys.exit(1)
    
    print(f"共找到 {len(source_files)} 个源文件")
    
    # 合并文件内容
    print("正在合并文件...")
    output_lines = []
    total_lines = 0
    
    for filepath in source_files:
        content = read_file_content(filepath)
        if content is None:
            continue
        
        # 计算文件行数
        file_lines = len(content.splitlines())
        total_lines += file_lines
        
        # 添加文件头信息
        output_lines.append("=" * 70)
        output_lines.append(f"文件路径: {filepath}")
        output_lines.append(f"文件行数: {file_lines}")
        output_lines.append("=" * 70)
        output_lines.append(content)
        output_lines.append("\n\n")  # 添加分隔空行
    
    # 写入输出文件
    try:
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.writelines(line + '\n' for line in output_lines)
        
        print(f"输出文件: {os.path.abspath(OUTPUT_FILE)}")
        print(f"总行数: {total_lines:,} 行")
        print("=" * 70)
        print("源代码收集完成！")
        print("=" * 70)
        
    except Exception as e:
        print(f"写入文件失败: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()