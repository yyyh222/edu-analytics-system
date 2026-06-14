import pymysql
import random
import os
from dotenv import load_dotenv

load_dotenv()

# 考试配置
EXAM_NAME = '期中考试'
EXAM_DATE = '2024-11-15'

# 学科配置
subjects = {
    '语文': {'full_score': 150},
    '数学': {'full_score': 150},
    '英语': {'full_score': 150},
    '物理': {'full_score': 100},
    '化学': {'full_score': 100},
    '生物': {'full_score': 100},
    '历史': {'full_score': 100},
    '地理': {'full_score': 100},
    '政治': {'full_score': 100}
}

# 年级学科配置
grade_subjects = {
    '高一': ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'],
    '高二': ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'],
    '高三': ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']
}

def get_db_connection():
    return pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', '123456'),
        database=os.getenv('DB_DATABASE', 'edu_analytics'),
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def generate_score(full_score, grade_factor=1.0):
    """生成符合正态分布的成绩，年级越高平均分越高"""
    base_score = 60 + random.random() * 30
    base_score *= grade_factor  # 年级系数
    
    if random.random() > 0.7:
        score = base_score + random.random() * 15
    else:
        score = base_score + random.random() * -10
    
    score = min(score, full_score)
    score = max(0, score)
    return round(score * 10) / 10

def get_subject_id(conn, subject_name, full_score):
    """获取或创建学科ID"""
    with conn.cursor() as cursor:
        cursor.execute("SELECT id FROM subjects WHERE subject_name = %s", (subject_name,))
        result = cursor.fetchone()
        if result:
            return result['id']
        cursor.execute("INSERT INTO subjects (subject_name, full_score) VALUES (%s, %s)", 
                      (subject_name, full_score))
        conn.commit()
        return cursor.lastrowid

def get_exam_id(conn):
    """获取或创建考试ID"""
    with conn.cursor() as cursor:
        cursor.execute("SELECT id FROM exams WHERE exam_name = %s", (EXAM_NAME,))
        result = cursor.fetchone()
        if result:
            return result['id']
        cursor.execute("""
            INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade)
            VALUES (%s, %s, %s, %s, %s)
        """, (EXAM_NAME, '期中考试', '当前学期', EXAM_DATE, '全部'))
        conn.commit()
        return cursor.lastrowid

def main():
    conn = get_db_connection()
    try:
        # 清空现有成绩数据
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM scores")
            conn.commit()
            print("已清空现有成绩数据")
        
        # 获取所有在读学生
        with conn.cursor() as cursor:
            cursor.execute("SELECT student_id, grade, student_no FROM students WHERE status = '在读'")
            students = cursor.fetchall()
        
        # 获取考试ID
        exam_id = get_exam_id(conn)
        
        total_scores = 0
        
        # 年级系数：高三 > 高二 > 高一
        grade_factors = {'高一': 0.95, '高二': 1.0, '高三': 1.05}
        
        for idx, student in enumerate(students):
            student_id = student['student_id']
            grade = student['grade']
            grade_factor = grade_factors.get(grade, 1.0)
            
            # 获取该年级的学科
            student_subjects = grade_subjects.get(grade, list(subjects.keys()))
            
            for subject_name in student_subjects:
                full_score = subjects[subject_name]['full_score']
                subject_id = get_subject_id(conn, subject_name, full_score)
                score = generate_score(full_score, grade_factor)
                
                # 获取班级ID
                class_num = (int(student['student_no']) - 2024001) // 40 + 1
                with conn.cursor() as cursor:
                    cursor.execute("SELECT class_id FROM classes WHERE class_name = %s", 
                                  (f"{grade}{class_num}班",))
                    class_result = cursor.fetchone()
                    class_id = class_result['class_id'] if class_result else 1
                
                # 插入成绩
                with conn.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO scores (student_id, subject_id, score, full_score, 
                                           exam_id, semester, class_id, subject)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """, (student_id, subject_id, str(score), full_score, 
                          exam_id, '当前学期', class_id, subject_name))
                
                total_scores += 1
                
            if (idx + 1) % 100 == 0:
                print(f"已处理学生 {idx + 1}, 当前成绩数: {total_scores}")
        
        conn.commit()
        print(f"\n数据生成完成！共生成 {total_scores} 条成绩记录")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
