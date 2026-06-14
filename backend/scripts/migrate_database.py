#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据库迁移脚本 - 重构成绩数据结构
"""

import pymysql
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 数据库连接配置
db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_DATABASE', 'edu_analytics'),
    'charset': 'utf8mb4'
}

def connect_db():
    return pymysql.connect(**db_config)

def execute_sql(conn, sql, params=None):
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            conn.commit()
            return cursor.fetchall() if cursor.description else None
    except Exception as e:
        print(f"SQL执行错误: {e}")
        conn.rollback()
        raise

def table_exists(conn, table_name):
    result = execute_sql(conn, f"SHOW TABLES LIKE '{table_name}'")
    return len(result) > 0

def column_exists(conn, table_name, column_name):
    result = execute_sql(conn, f"DESCRIBE {table_name}")
    columns = [row[0] for row in result]
    return column_name in columns

def main():
    conn = connect_db()
    try:
        print("=== 开始数据库重构 ===")
        
        # 1. 创建考试表（如果不存在）
        if not table_exists(conn, 'exams'):
            print("1. 创建考试表...")
            execute_sql(conn, """
                CREATE TABLE IF NOT EXISTS exams (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    exam_name VARCHAR(100) NOT NULL,
                    exam_type VARCHAR(20) NOT NULL,
                    semester VARCHAR(20) NOT NULL,
                    exam_date DATE NOT NULL,
                    grade VARCHAR(20) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
        else:
            print("1. 考试表已存在，跳过")
        
        # 2. 创建科目表（如果不存在）
        if not table_exists(conn, 'subjects'):
            print("2. 创建科目表...")
            execute_sql(conn, """
                CREATE TABLE IF NOT EXISTS subjects (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    subject_name VARCHAR(50) NOT NULL,
                    subject_code VARCHAR(20) UNIQUE NOT NULL,
                    full_score INT DEFAULT 100
                );
            """)
        else:
            print("2. 科目表已存在，跳过")
        
        # 3. 插入科目数据（如果表为空）
        if table_exists(conn, 'subjects'):
            count = execute_sql(conn, "SELECT COUNT(*) FROM subjects")[0][0]
            if count == 0:
                print("3. 插入科目数据...")
                subjects = [
                    ('语文', 'CHN', 150),
                    ('数学', 'MATH', 150),
                    ('英语', 'ENG', 150),
                    ('物理', 'PHY', 100),
                    ('化学', 'CHEM', 100),
                    ('生物', 'BIO', 100),
                    ('历史', 'HIST', 100),
                    ('地理', 'GEO', 100),
                    ('政治', 'POL', 100)
                ]
                for subj in subjects:
                    execute_sql(conn, "INSERT INTO subjects (subject_name, subject_code, full_score) VALUES (%s, %s, %s)", subj)
            else:
                print("3. 科目数据已存在，跳过")
        
        # 4. 插入考试数据（如果表为空）
        if table_exists(conn, 'exams'):
            count = execute_sql(conn, "SELECT COUNT(*) FROM exams")[0][0]
            if count == 0:
                print("4. 插入考试数据...")
                exams = [
                    ('高一上第一次月考', '月考', '2024上', '2024-10-15', '高一'),
                    ('高一上期中考试', '期中', '2024上', '2024-11-20', '高一'),
                    ('高一上第二次月考', '月考', '2024上', '2024-12-10', '高一'),
                    ('高一上期末考试', '期末', '2024上', '2025-01-15', '高一'),
                    ('高一下第一次月考', '月考', '2025下', '2025-03-20', '高一'),
                    ('高一下期中考试', '期中', '2025下', '2025-04-25', '高一'),
                    ('高一下第二次月考', '月考', '2025下', '2025-05-20', '高一'),
                    ('高一下期末考试', '期末', '2025下', '2025-06-25', '高一'),
                    ('高二上第一次月考', '月考', '2025上', '2025-10-15', '高二'),
                    ('高二上期中考试', '期中', '2025上', '2025-11-20', '高二'),
                    ('高二上第二次月考', '月考', '2025上', '2025-12-10', '高二'),
                    ('高二上期末考试', '期末', '2025上', '2026-01-15', '高二'),
                    ('高二下第一次月考', '月考', '2026下', '2026-03-20', '高二'),
                    ('高二下期中考试', '期中', '2026下', '2026-04-25', '高二'),
                    ('高二下第二次月考', '月考', '2026下', '2026-05-20', '高二'),
                    ('高二下期末考试', '期末', '2026下', '2026-06-25', '高二'),
                    ('高三一模', '模拟', '2026上', '2026-11-15', '高三'),
                    ('高三二模', '模拟', '2026上', '2026-12-20', '高三'),
                    ('高三三模', '模拟', '2027下', '2027-03-15', '高三'),
                    ('高考', '高考', '2027下', '2027-06-07', '高三')
                ]
                for exam in exams:
                    execute_sql(conn, "INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade) VALUES (%s, %s, %s, %s, %s)", exam)
            else:
                print("4. 考试数据已存在，跳过")
        
        # 5. 更新成绩表 - 添加字段（如果不存在）
        if table_exists(conn, 'scores'):
            if not column_exists(conn, 'scores', 'exam_id'):
                print("5. 添加exam_id字段...")
                execute_sql(conn, "ALTER TABLE scores ADD COLUMN exam_id INT AFTER score_id;")
            else:
                print("5. exam_id字段已存在，跳过")
            
            if not column_exists(conn, 'scores', 'subject_id'):
                print("6. 添加subject_id字段...")
                execute_sql(conn, "ALTER TABLE scores ADD COLUMN subject_id INT AFTER exam_id;")
            else:
                print("6. subject_id字段已存在，跳过")
        
        # 7. 更新成绩数据关联
        print("7. 更新成绩数据关联...")
        # 获取科目ID映射
        subjects_map = execute_sql(conn, "SELECT id, subject_name FROM subjects")
        subject_dict = {name: id for id, name in subjects_map}
        
        # 更新成绩记录
        scores = execute_sql(conn, "SELECT score_id, subject, semester FROM scores WHERE exam_id IS NULL OR subject_id IS NULL")
        for score_id, subject, semester in scores:
            subject_id = subject_dict.get(subject)
            if not subject_id:
                print(f"警告：未找到科目 {subject}")
                continue
            
            # 根据学期分配考试ID
            semester_exam_map = {
                '2024上': 1,
                '2024下': 2,
                '2025上': 5,
                '2025下': 6
            }
            exam_id = semester_exam_map.get(semester, 1)
            
            execute_sql(conn, "UPDATE scores SET exam_id = %s, subject_id = %s WHERE score_id = %s", (exam_id, subject_id, score_id))
        
        # 8. 更新学生状态
        print("8. 更新学生状态...")
        execute_sql(conn, "UPDATE students SET grade = '2024级', status = '在读', enrollment_date = '2024-09-01' WHERE grade IS NULL;")
        
        print("=== 数据库重构完成！ ===")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
