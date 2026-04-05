import numpy as np
import pandas as pd
import json

# 生成学生数据
def generate_students(n=100):
    students = []
    for i in range(1, n+1):
        student = {
            'id': i,
            'name': f'Student_{i}',
            'gender': np.random.choice(['Male', 'Female']),
            'class_id': np.random.randint(1, 5),
            'age': np.random.randint(15, 20)
        }
        students.append(student)
    return students

# 生成课程数据
def generate_courses():
    courses = [
        {'id': 1, 'course_name': 'Mathematics', 'teacher_id': 1, 'credit': 4},
        {'id': 2, 'course_name': 'English', 'teacher_id': 2, 'credit': 4},
        {'id': 3, 'course_name': 'Physics', 'teacher_id': 3, 'credit': 3},
        {'id': 4, 'course_name': 'Chemistry', 'teacher_id': 4, 'credit': 3},
        {'id': 5, 'course_name': 'Computer Science', 'teacher_id': 5, 'credit': 4}
    ]
    return courses

# 生成成绩数据
def generate_scores(students, courses):
    scores = []
    for student in students:
        for course in courses:
            score = {
                'id': len(scores) + 1,
                'student_id': student['id'],
                'course_id': course['id'],
                'score': np.random.randint(60, 101),
                'exam_date': f'2024-01-{np.random.randint(1, 31):02d}'
            }
            scores.append(score)
    return scores

# 生成数据并保存
students = generate_students()
courses = generate_courses()
scores = generate_scores(students, courses)

# 保存为JSON文件
with open('../data/mock/students.json', 'w', encoding='utf8') as f:
    json.dump(students, f, ensure_ascii=False, indent=2)

with open('../data/mock/courses.json', 'w', encoding='utf8') as f:
    json.dump(courses, f, ensure_ascii=False, indent=2)

with open('../data/mock/scores.json', 'w', encoding='utf8') as f:
    json.dump(scores, f, ensure_ascii=False, indent=2)

print('Mock data generated successfully!')
