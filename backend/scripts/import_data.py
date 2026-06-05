#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将生成的数据直接导入MySQL数据库
"""

import pymysql

# 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'charset': 'utf8mb4'
}

def import_data():
    # 读取SQL文件
    with open('education_data.sql', 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 按分号分割SQL语句（处理多行语句）
    sql_statements = []
    current_statement = ""
    
    for line in sql_content.split('\n'):
        # 跳过注释和空行
        if line.strip().startswith('--') or line.strip() == '':
            continue
        
        current_statement += line + '\n'
        
        # 如果以分号结尾，说明是一条完整的语句
        if line.strip().endswith(';'):
            sql_statements.append(current_statement.strip())
            current_statement = ""
    
    # 连接数据库
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    
    try:
        # 执行所有SQL语句
        for i, sql in enumerate(sql_statements):
            try:
                cursor.execute(sql)
                conn.commit()
                print(f"执行成功: {i+1}/{len(sql_statements)}")
            except Exception as e:
                print(f"执行失败 ({i+1}): {str(e)[:100]}")
                conn.rollback()
        
        print("\n数据导入完成！")
        
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    import_data()