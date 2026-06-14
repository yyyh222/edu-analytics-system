#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
修复科目数据关联
"""

import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_DATABASE', 'edu_analytics'),
    'charset': 'utf8mb4'
}

def main():
    conn = pymysql.connect(**db_config)
    try:
        # 获取科目映射
        cursor = conn.cursor()
        cursor.execute("SELECT id, subject_name FROM subjects")
        subject_dict = {row[1]: row[0] for row in cursor.fetchall()}
        print("科目映射:", subject_dict)
        
        # 更新未关联的成绩
        cursor.execute("SELECT score_id, subject FROM scores WHERE subject_id IS NULL")
        unlinked_scores = cursor.fetchall()
        print(f"找到 {len(unlinked_scores)} 条未关联的成绩")
        
        for score_id, subject in unlinked_scores:
            subject_id = subject_dict.get(subject)
            if subject_id:
                cursor.execute("UPDATE scores SET subject_id = %s WHERE score_id = %s", (subject_id, score_id))
                print(f"更新成绩 {score_id}: {subject} -> {subject_id}")
        
        conn.commit()
        print("完成！")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
