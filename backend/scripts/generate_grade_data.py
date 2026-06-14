#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
重新生成学生数据，直接按年级划分
"""

import pymysql
import os
import random
from dotenv import load_dotenv

load_dotenv()

db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_DATABASE', 'edu_analytics'),
    'charset': 'utf8mb4'
}

# 姓名列表
first_names = ['张', '李', '王', '刘', '陈', '杨', '赵', '黄', '周', '吴', 
               '徐', '孙', '马', '朱', '胡', '林', '郭', '何', '罗', '高']
last_names = ['伟', '强', '磊', '洋', '勇', '杰', '涛', '明', '峰', '军',
              '芳', '娜', '静', '丽', '敏', '燕', '霞', '婷', '雪', '梅']

def generate_student(grade, base_id, index):
    """生成单个学生数据"""
    gender = random.choice(['男', '女'])
    if gender == '男':
        name = random.choice(first_names) + random.choice(last_names[:10])
    else:
        name = random.choice(first_names) + random.choice(last_names[10:])
    
    # 根据年级生成学号
    grade_code = {
        '高一': '2026',
        '高二': '2025', 
        '高三': '2024',
        '毕业': '2021'
    }
    
    student_no = f"{grade_code[grade]}{str(base_id + index).zfill(3)}"
    
    # 入学日期
    enroll_year = int(grade_code[grade])
    enrollment_date = f"{enroll_year}-09-01"
    
    # 毕业日期
    graduation_date = f"{enroll_year + 3}-06-30" if grade == '毕业' else None
    
    # 状态
    status = '在读' if grade != '毕业' else '毕业'
    
    # 班级方向（文科/理科）
    track = random.choice(['文科', '理科'])
    
    return {
        'name': name,
        'student_no': student_no,
        'grade': grade,  # 直接存储年级
        'status': status,
        'enrollment_date': enrollment_date,
        'graduation_date': graduation_date,
        'track': track
    }

def main():
    conn = pymysql.connect(**db_config)
    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        
        # 先删除关联表数据
        print("清空关联表数据...")
        cursor.execute("DELETE FROM student_classes")
        cursor.execute("DELETE FROM scores")
        cursor.execute("DELETE FROM students")
        conn.commit()
        
        # 按年级生成学生
        grade_config = [
            {'grade': '高一', 'count': 300},
            {'grade': '高二', 'count': 300},
            {'grade': '高三', 'count': 300},
            {'grade': '毕业', 'count': 100}
        ]
        
        total_students = []
        base_id = 1
        
        for config in grade_config:
            grade = config['grade']
            count = config['count']
            print(f"生成{grade}学生数据 ({count}人)...")
            
            for i in range(count):
                student = generate_student(grade, base_id, i)
                total_students.append(student)
            
            base_id += count
        
        # 插入学生数据
        print("\n插入学生数据...")
        insert_sql = """
            INSERT INTO students (name, student_no, grade, status, enrollment_date, graduation_date, track)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        for student in total_students:
            cursor.execute(insert_sql, (
                student['name'],
                student['student_no'],
                student['grade'],
                student['status'],
                student['enrollment_date'],
                student['graduation_date'],
                student['track']
            ))
        
        conn.commit()
        print(f"\n✅ 数据生成完成！共生成 {len(total_students)} 名学生")
        
        # 统计结果
        cursor.execute("SELECT grade, COUNT(*) as count FROM students GROUP BY grade")
        results = cursor.fetchall()
        print("\n各年级学生分布：")
        for row in results:
            print(f"  {row['grade']}: {row['count']} 人")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
