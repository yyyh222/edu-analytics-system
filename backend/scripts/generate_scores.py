import pymysql
import random
import os
from dotenv import load_dotenv

load_dotenv()

# 当前学期配置 - 设置为高三下可以生成所有6个学期的数据
CURRENT_SEMESTER = '高三下'
semester_order = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下']
current_semester_index = semester_order.index(CURRENT_SEMESTER)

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

def get_db_connection():
    return pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', '123456'),
        database=os.getenv('DB_DATABASE', 'edu_analytics'),
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def generate_score(full_score):
    """生成符合正态分布的成绩"""
    base_score = 60 + random.random() * 35
    if random.random() > 0.7:
        score = base_score + random.random() * 15
    else:
        score = base_score + random.random() * -10
    score = min(score, full_score)
    score = max(0, score)
    return round(score * 10) / 10

def get_subject_id(conn, subject_name):
    """获取学科ID"""
    with conn.cursor() as cursor:
        cursor.execute("SELECT id FROM subjects WHERE subject_name = %s", (subject_name,))
        result = cursor.fetchone()
        if result:
            return result['id']
        # 如果不存在，插入新学科
        cursor.execute("INSERT INTO subjects (subject_name, full_score) VALUES (%s, %s)", 
                      (subject_name, subjects[subject_name]['full_score']))
        conn.commit()
        return cursor.lastrowid

def get_exam_id(conn, semester, grade):
    """获取考试ID"""
    with conn.cursor() as cursor:
        exam_name = f"{grade}{semester[-1]}期末考试"
        cursor.execute("SELECT id FROM exams WHERE exam_name = %s", (exam_name,))
        result = cursor.fetchone()
        if result:
            return result['id']
        # 如果不存在，插入新考试
        cursor.execute("""
            INSERT INTO exams (exam_name, exam_type, semester, exam_date, grade)
            VALUES (%s, %s, %s, %s, %s)
        """, (exam_name, '期末考试', semester, f"2024-01-15", grade))
        conn.commit()
        return cursor.lastrowid

def get_class_id(conn, grade, class_num):
    """获取班级ID"""
    class_name = f"{grade}{class_num}班"
    with conn.cursor() as cursor:
        cursor.execute("SELECT class_id FROM classes WHERE class_name = %s", (class_name,))
        result = cursor.fetchone()
        if result:
            return result['class_id']
        return None

def main():
    conn = get_db_connection()
    try:
        # 清空现有成绩数据
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM scores")
            conn.commit()
            print("已清空现有成绩数据")
        
        # 获取所有学生
        with conn.cursor() as cursor:
            cursor.execute("SELECT student_id, grade, student_no FROM students WHERE status = '在读'")
            students = cursor.fetchall()
        
        total_scores = 0
        
        for student in students:
            student_id = student['student_id']
            grade = student['grade']
            student_no = student['student_no']
            
            # 根据年级确定有成绩的学期范围
            grade_max_index = {'高一': 1, '高二': 3, '高三': 5}[grade]
            last_completed_index = current_semester_index - 1
            actual_last_index = min(grade_max_index, last_completed_index)
            
            if actual_last_index < 0:
                continue
            
            # 获取班级号
            class_num = int(student_no[4:6]) if len(student_no) >= 6 else 1
            
            for sem_idx in range(0, actual_last_index + 1):
                semester = semester_order[sem_idx]
                exam_grade = ['高一', '高二', '高三'][sem_idx // 2]
                
                exam_id = get_exam_id(conn, semester, exam_grade)
                class_id = get_class_id(conn, exam_grade, class_num) or 1
                
                for subject_name, config in subjects.items():
                    subject_id = get_subject_id(conn, subject_name)
                    score = generate_score(config['full_score'])
                    
                    with conn.cursor() as cursor:
                        cursor.execute("""
                            INSERT INTO scores (student_id, subject_id, exam_id, class_id, 
                                               subject, score, full_score, semester)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """, (student_id, subject_id, exam_id, class_id, 
                              subject_name, score, config['full_score'], semester))
                
                total_scores += len(subjects)
            
            if student_id % 100 == 0:
                print(f"已处理学生 {student_id}, 当前成绩数: {total_scores}")
        
        conn.commit()
        print(f"\n数据生成完成！共生成 {total_scores} 条成绩记录")
        
    finally:
        conn.close()

if __name__ == '__main__':
    main()
