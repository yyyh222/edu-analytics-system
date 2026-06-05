#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
将 Markdown 文件中的代码部分提取并转换为 PDF（过滤非ASCII字符）
用于软著申请材料准备
"""

from fpdf import FPDF
import re

def remove_non_ascii(text):
    """移除文本中的非ASCII字符"""
    return ''.join(char for char in text if ord(char) < 128)

def extract_code_blocks(input_file):
    """提取 Markdown 文件中的代码块"""
    code_blocks = []
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    in_code_block = False
    current_block = []
    
    for line in lines:
        if line.startswith('```'):
            if in_code_block:
                code_blocks.append('\n'.join(current_block))
                current_block = []
            in_code_block = not in_code_block
        elif in_code_block:
            # 移除非ASCII字符
            cleaned_line = remove_non_ascii(line)
            current_block.append(cleaned_line)
    
    return code_blocks

def code_to_pdf(input_file, output_file):
    """将代码块转换为 PDF"""
    code_blocks = extract_code_blocks(input_file)
    
    # 创建 PDF 对象
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # 设置字体（使用内置字体）
    pdf.set_font('Courier', '', 10)
    pdf.set_text_color(30, 30, 30)
    
    # 添加标题
    pdf.set_font('Helvetica', 'B', 14)
    pdf.cell(0, 12, 'Source Code for High School Education Data Analysis System', new_x='LMARGIN', new_y='NEXT')
    pdf.set_font('Helvetica', '', 10)
    pdf.cell(0, 8, 'Version: 1.0.0', new_x='LMARGIN', new_y='NEXT')
    pdf.cell(0, 8, 'Language: Python / JavaScript (Vue.js)', new_x='LMARGIN', new_y='NEXT')
    pdf.cell(0, 8, 'Module: Backend API & Frontend Dashboard', new_x='LMARGIN', new_y='NEXT')
    pdf.cell(0, 12, '', new_x='LMARGIN', new_y='NEXT')
    
    line_count = 0
    
    for idx, block in enumerate(code_blocks):
        lines = block.split('\n')
        
        # 添加代码块标题
        pdf.set_font('Helvetica', 'B', 10)
        pdf.cell(0, 8, f'--- Code Block {idx + 1} ---', new_x='LMARGIN', new_y='NEXT')
        pdf.set_font('Courier', '', 10)
        
        for line in lines:
            # 跳过空行
            if not line.strip():
                continue
                
            # 处理长行
            if len(line) > 85:
                chunks = [line[i:i+85] for i in range(0, len(line), 85)]
                for chunk in chunks:
                    pdf.cell(0, 4, chunk, new_x='LMARGIN', new_y='NEXT')
                    line_count += 1
                    if line_count % 50 == 0:
                        pdf.add_page()
            else:
                pdf.cell(0, 4, line, new_x='LMARGIN', new_y='NEXT')
                line_count += 1
                if line_count % 50 == 0:
                    pdf.add_page()
        
        # 代码块之间的空行
        pdf.cell(0, 6, '', new_x='LMARGIN', new_y='NEXT')
    
    # 输出 PDF
    pdf.output(output_file)
    print(f"PDF 文件已生成: {output_file}")
    print(f"总行数: {line_count}")

if __name__ == '__main__':
    input_file = r'e:\bishe\SOFTWARE_SOURCE_CODE.md'
    output_file = r'e:\bishe\SOFTWARE_SOURCE_CODE.pdf'
    code_to_pdf(input_file, output_file)
