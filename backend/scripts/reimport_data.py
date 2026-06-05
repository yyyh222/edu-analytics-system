#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清空数据库并重新导入完整数据
"""

import pymysql

# 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'charset': 'utf8mb4'
}

def recreate_database():
    # 连接数据库（不指定数据库）
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    
    try:
        # 删除旧数据库
        cursor.execute("DROP DATABASE IF EXISTS edu_analytics")
        print("已删除旧数据库")
        
        # 创建新数据库
        cursor.execute("CREATE DATABASE edu_analytics CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("已创建新数据库")
        
        conn.commit()
        
    finally:
        cursor.close()
        conn.close()

def import_data():
    # 读取SQL文件
    with open('education_data.sql', 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 按分号分割SQL语句
    sql_statements = []
    current_statement = ""
    
    for line in sql_content.split('\n'):
        # 跳过注释、空行和USE语句（因为我们已经切换到正确的数据库）
        if line.strip().startswith('--') or line.strip() == '' or line.strip().upper().startswith('USE '):
            continue
        
        current_statement += line + '\n'
        
        # 如果以分号结尾，说明是一条完整的语句
        if line.strip().endswith(';'):
            sql_statements.append(current_statement.strip())
            current_statement = ""
    
    # 连接到edu_analytics数据库
    db_config_with_db = db_config.copy()
    db_config_with_db['database'] = 'edu_analytics'
    conn = pymysql.connect(**db_config_with_db)
    cursor = conn.cursor()
    
    try:
        # 关闭外键检查以避免删除表时的约束问题
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # 执行所有SQL语句
        total = len(sql_statements)
        success_count = 0
        
        for i, sql in enumerate(sql_statements):
            try:
                cursor.execute(sql)
                success_count += 1
                print(f"\r执行进度: {i+1}/{total} ({success_count}成功)", end='')
            except Exception as e:
                print(f"\n执行失败 ({i+1}): {str(e)[:100]}")
                conn.rollback()
        
        # 重新启用外键检查
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        conn.commit()
        print(f"\n\n数据导入完成！成功执行 {success_count}/{total} 条语句")
        
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    print("开始重新创建数据库...")
    recreate_database()
    print("\n开始导入数据...")
    import_data()