#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
修复成绩数据，确保不同年级学生有对应年级的成绩记录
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
        cursor = conn.cursor(pymysql.cursors.DictCursor)  # 使用DictCursor
        
        # 获取各年级对应的考试ID
        print("获取各年级考试ID...")
        cursor.execute("SELECT id, grade FROM exams")
        exam_grade_map = {row['id']: row['grade'] for row in cursor.fetchall()}
        
        # 获取各年级考试列表
        cursor.execute("SELECT id FROM exams WHERE grade = '高一'")
        gaoyi_exams = [row['id'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT id FROM exams WHERE grade = '高二'")
        gaoer_exams = [row['id'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT id FROM exams WHERE grade = '高三'")
        gaosan_exams = [row['id'] for row in cursor.fetchall()]
        
        print(f"高一考试: {gaoyi_exams}")
        print(f"高二考试: {gaoer_exams}")
        print(f"高三考试: {gaosan_exams}")
        
        # 获取学生及其年级
        print("\n获取学生年级信息...")
        cursor.execute("SELECT student_id, grade FROM students WHERE grade IS NOT NULL")
        students = cursor.fetchall()
        
        # 按年级分组学生
        grade_students = {
            '高一': [],  # 2026级
            '高二': [],  # 2025级
            '高三': [],  # 2024级
            '毕业': []   # 2021级
        }
        
        for student in students:
            student_id = student['student_id']
            grade = student['grade']
            
            # 根据入学年级判断当前年级
            if grade == '2026级':
                grade_students['高一'].append(student_id)
            elif grade == '2025级':
                grade_students['高二'].append(student_id)
            elif grade == '2024级':
                grade_students['高三'].append(student_id)
            elif grade == '2021级':
                grade_students['毕业'].append(student_id)
        
        print(f"高一学生数: {len(grade_students['高一'])}")
        print(f"高二学生数: {len(grade_students['高二'])}")
        print(f"高三学生数: {len(grade_students['高三'])}")
        print(f"毕业学生数: {len(grade_students['毕业'])}")
        
        # 更新成绩数据，确保每个年级的学生有对应年级的考试成绩
        print("\n更新成绩数据...")
        
        # 对于高一学生，分配高一的考试
        if grade_students['高一'] and gaoyi_exams:
            for student_id in grade_students['高一']:
                # 获取该学生的成绩记录
                cursor.execute("SELECT score_id, semester FROM scores WHERE student_id = %s", (student_id,))
                scores = cursor.fetchall()
                
                exam_index = 0
                for score in scores:
                    exam_id = gaoyi_exams[exam_index % len(gaoyi_exams)]
                    cursor.execute("UPDATE scores SET exam_id = %s WHERE score_id = %s", (exam_id, score['score_id']))
                    exam_index += 1
        
        # 对于高二学生，分配高一和高二的考试
        if grade_students['高二'] and (gaoyi_exams + gaoer_exams):
            all_exams = gaoyi_exams + gaoer_exams
            for student_id in grade_students['高二']:
                cursor.execute("SELECT score_id, semester FROM scores WHERE student_id = %s", (student_id,))
                scores = cursor.fetchall()
                
                exam_index = 0
                for score in scores:
                    exam_id = all_exams[exam_index % len(all_exams)]
                    cursor.execute("UPDATE scores SET exam_id = %s WHERE score_id = %s", (exam_id, score['score_id']))
                    exam_index += 1
        
        # 对于高三学生，分配高一、高二和高三的考试
        if grade_students['高三'] and (gaoyi_exams + gaoer_exams + gaosan_exams):
            all_exams = gaoyi_exams + gaoer_exams + gaosan_exams
            for student_id in grade_students['高三']:
                cursor.execute("SELECT score_id, semester FROM scores WHERE student_id = %s", (student_id,))
                scores = cursor.fetchall()
                
                exam_index = 0
                for score in scores:
                    exam_id = all_exams[exam_index % len(all_exams)]
                    cursor.execute("UPDATE scores SET exam_id = %s WHERE score_id = %s", (exam_id, score['score_id']))
                    exam_index += 1
        
        # 对于毕业学生，分配完整三年的考试
        if grade_students['毕业'] and (gaoyi_exams + gaoer_exams + gaosan_exams):
            all_exams = gaoyi_exams + gaoer_exams + gaosan_exams
            for student_id in grade_students['毕业']:
                cursor.execute("SELECT score_id, semester FROM scores WHERE student_id = %s", (student_id,))
                scores = cursor.fetchall()
                
                exam_index = 0
                for score in scores:
                    exam_id = all_exams[exam_index % len(all_exams)]
                    cursor.execute("UPDATE scores SET exam_id = %s WHERE score_id = %s", (exam_id, score['score_id']))
                    exam_index += 1
        
        conn.commit()
        print("\n数据更新完成！")
        
        # 验证结果
        print("\n验证结果：")
        cursor.execute("""
            SELECT e.grade as exam_grade, stu.grade as student_grade, COUNT(*) as count
            FROM scores s
            JOIN students stu ON s.student_id = stu.student_id
            JOIN exams e ON s.exam_id = e.id
            GROUP BY e.grade, stu.grade
            ORDER BY stu.grade, e.grade
        """)
        results = cursor.fetchall()
        for row in results:
            print(f"学生年级: {row['student_grade']}, 考试年级: {row['exam_grade']}, 记录数: {row['count']}")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
