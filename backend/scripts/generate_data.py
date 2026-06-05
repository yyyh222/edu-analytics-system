#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高中教育数据分析系统 - 数据生成脚本
生成三年完整的模拟数据，贴合真实教学场景

数据结构：
- 学生表：1000条记录（静态，一个学生只存一条）
- 班级表：75个班级（高一25个、高二25个、高三25个）
- 教师表：50名教师（包含班主任）
- 成绩表：约39000条记录（1000学生×6学期×6-9科目）

特点：
- 高一上不分科，高一下开始文理分科
- 同一批学生跟着三年（通过student_id关联）
- 学生表是静态的，学期变化通过成绩表体现
"""

import random

# 科目及满分配置
SUBJECTS = {
    '高一上': ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治'],
    '理科': ['语文', '数学', '英语', '物理', '化学', '生物'],
    '文科': ['语文', '数学', '英语', '历史', '地理', '政治']
}

FULL_SCORES = {
    '语文': 150,
    '数学': 150,
    '英语': 150,
    '物理': 100,
    '化学': 100,
    '生物': 100,
    '历史': 100,
    '地理': 100,
    '政治': 100
}

# 姓名生成
FIRST_NAMES = ['张', '李', '王', '刘', '陈', '杨', '黄', '赵', '周', '吴',
               '徐', '孙', '马', '朱', '胡', '郭', '何', '林', '罗', '高',
               '梁', '谢', '宋', '唐', '许', '邓', '冯', '韩', '曹', '曾']

LAST_NAMES = ['伟', '强', '丽', '敏', '静', '磊', '军', '涛', '鹏', '艳',
              '杰', '娜', '峰', '亮', '萍', '勇', '超', '燕', '波', '华']

def generate_name():
    """生成随机姓名"""
    return random.choice(FIRST_NAMES) + random.choice(LAST_NAMES)

def generate_student_no(base_id):
    """生成学号（唯一，不随年级变化）"""
    return f"G2024{str(base_id).zfill(4)}"

def generate_employee_id(index):
    """生成工号"""
    return f"T{str(index).zfill(3)}"

def generate_score(student_ability, subject, semester, is_arts, base_score=None):
    """
    生成成绩
    - student_ability: 学生综合能力 (0.5-1.0)
    - subject: 科目名称
    - semester: 学期
    - is_arts: 是否文科
    - base_score: 基础分数（用于保持成绩连续性）
    """
    full_score = FULL_SCORES[subject]
    
    # 确定科目倾向（理科生理科学得好，文科生文科学得好）
    science_subjects = ['物理', '化学', '生物']
    arts_subjects = ['历史', '地理', '政治']
    
    if subject in science_subjects:
        if is_arts:
            ability = student_ability * 0.75
        else:
            ability = student_ability
    elif subject in arts_subjects:
        if is_arts:
            ability = student_ability
        else:
            ability = student_ability * 0.75
    else:
        ability = student_ability
    
    # 根据学期调整：随着年级升高，学生能力提升
    semester_bonus = {
        '高一上': 0.0,
        '高一下': 0.02,
        '高二上': 0.05,
        '高二下': 0.08,
        '高三上': 0.10,
        '高三下': 0.12
    }
    ability += semester_bonus.get(semester, 0)
    
    # 生成基础分数
    mean_score = full_score * ability
    std_dev = full_score * 0.08
    
    # 如果有基础分数，保持一定的连续性
    if base_score is not None:
        mean_score = base_score * 0.7 + mean_score * 0.3
    
    # 生成正态分布的分数
    score = random.normalvariate(mean_score, std_dev)
    
    # 限制分数范围
    score = max(0, min(full_score, score))
    
    return round(score, 1)

def generate_sql():
    """生成完整的SQL脚本"""
    sql_parts = []
    
    # 创建数据库
    sql_parts.append("""-- 高中教育数据分析系统 - 完整数据脚本
-- 包含：学生表、班级表、教师表、成绩表
-- 数据量：1000名学生 × 6个学期 = 约39000条成绩记录

-- 创建数据库
CREATE DATABASE IF NOT EXISTS edu_analytics DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE edu_analytics;""")
    
    # 班级表
    sql_parts.append("""
-- 班级表
DROP TABLE IF EXISTS classes;
CREATE TABLE classes (
    class_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '班级ID',
    class_name VARCHAR(50) NOT NULL COMMENT '班级名称',
    grade VARCHAR(10) NOT NULL COMMENT '年级',
    head_teacher_id INT COMMENT '班主任ID',
    track VARCHAR(10) DEFAULT '' COMMENT '分科方向：文科/理科',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='班级表';""")
    
    # 教师表
    sql_parts.append("""
-- 教师表
DROP TABLE IF EXISTS teachers;
CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '教师ID',
    name VARCHAR(50) NOT NULL COMMENT '姓名',
    employee_id VARCHAR(20) UNIQUE NOT NULL COMMENT '工号',
    subjects VARCHAR(100) NOT NULL COMMENT '任教科目（逗号分隔）',
    is_head_teacher TINYINT(1) DEFAULT 0 COMMENT '是否班主任',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='教师表';""")
    
    # 学生表（静态表，一个学生一条记录）
    sql_parts.append("""
-- 学生表
DROP TABLE IF EXISTS students;
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '学生ID',
    name VARCHAR(50) NOT NULL COMMENT '姓名',
    student_no VARCHAR(20) UNIQUE NOT NULL COMMENT '学号',
    track VARCHAR(10) DEFAULT '' COMMENT '分科方向：文科/理科',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生表';""")
    
    # 学生班级关系表（记录学生在不同学期的班级）
    sql_parts.append("""
-- 学生班级关系表
DROP TABLE IF EXISTS student_classes;
CREATE TABLE student_classes (
    student_class_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '关系ID',
    student_id INT NOT NULL COMMENT '学生ID',
    class_id INT NOT NULL COMMENT '班级ID',
    semester VARCHAR(20) NOT NULL COMMENT '学期',
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (class_id) REFERENCES classes(class_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生班级关系表';""")
    
    # 成绩表
    sql_parts.append("""
-- 成绩表
DROP TABLE IF EXISTS scores;
CREATE TABLE scores (
    score_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '成绩ID',
    student_id INT NOT NULL COMMENT '学生ID',
    subject VARCHAR(20) NOT NULL COMMENT '科目',
    score DECIMAL(5,1) NOT NULL COMMENT '分数',
    full_score INT NOT NULL COMMENT '满分',
    semester VARCHAR(20) NOT NULL COMMENT '学期',
    class_id INT NOT NULL COMMENT '班级ID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (class_id) REFERENCES classes(class_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='成绩表';""")
    
    # 教师任课表
    sql_parts.append("""
-- 教师任课表
DROP TABLE IF EXISTS teacher_classes;
CREATE TABLE teacher_classes (
    teacher_class_id INT PRIMARY KEY AUTO_INCREMENT COMMENT '任课记录ID',
    teacher_id INT NOT NULL COMMENT '教师ID',
    class_id INT NOT NULL COMMENT '班级ID',
    subject VARCHAR(20) NOT NULL COMMENT '任教科目',
    FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id),
    FOREIGN KEY (class_id) REFERENCES classes(class_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='教师任课表';""")
    
    # 生成教师数据（50名教师）
    teachers = []
    subjects_all = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']
    
    for i in range(1, 51):
        name = generate_name()
        employee_id = generate_employee_id(i)
        num_subjects = random.randint(1, 2)
        subject_list = random.sample(subjects_all, num_subjects)
        subjects = ','.join(subject_list)
        is_head_teacher = 1 if random.random() < 0.5 else 0
        
        teachers.append({
            'teacher_id': i,
            'name': name,
            'employee_id': employee_id,
            'subjects': subjects,
            'is_head_teacher': is_head_teacher
        })
    
    # 教师插入语句
    sql_parts.append("\n-- 插入教师数据（50名教师）\nINSERT INTO teachers (name, employee_id, subjects, is_head_teacher) VALUES")
    teacher_values = []
    for t in teachers:
        teacher_values.append(f"('{t['name']}', '{t['employee_id']}', '{t['subjects']}', {t['is_head_teacher']})")
    sql_parts.append(',\n'.join(teacher_values) + ';')
    
    # 生成班级数据（75个班级）
    classes = []
    
    # 高一班级（1-25班）- 不分科
    class_id = 1
    head_teacher_idx = 0
    for i in range(1, 26):
        class_name = f'高一{i}班'
        ht_id = teachers[head_teacher_idx % len(teachers)]['teacher_id']
        head_teacher_idx += 1
        classes.append({
            'class_id': class_id,
            'class_name': class_name,
            'grade': '高一',
            'head_teacher_id': ht_id,
            'track': ''
        })
        class_id += 1
    
    # 高二班级（26-50班）- 理科班15个，文科班10个
    for i in range(1, 26):
        if i <= 15:
            class_name = f'高二{i}班'
            track = '理科'
        else:
            class_name = f'高二{i}班'
            track = '文科'
        ht_id = teachers[head_teacher_idx % len(teachers)]['teacher_id']
        head_teacher_idx += 1
        classes.append({
            'class_id': class_id,
            'class_name': class_name,
            'grade': '高二',
            'head_teacher_id': ht_id,
            'track': track
        })
        class_id += 1
    
    # 高三班级（51-75班）- 理科班15个，文科班10个
    for i in range(1, 26):
        if i <= 15:
            class_name = f'高三{i}班'
            track = '理科'
        else:
            class_name = f'高三{i}班'
            track = '文科'
        ht_id = teachers[head_teacher_idx % len(teachers)]['teacher_id']
        head_teacher_idx += 1
        classes.append({
            'class_id': class_id,
            'class_name': class_name,
            'grade': '高三',
            'head_teacher_id': ht_id,
            'track': track
        })
        class_id += 1
    
    # 班级插入语句
    sql_parts.append("\n-- 插入班级数据（75个班级）\nINSERT INTO classes (class_id, class_name, grade, head_teacher_id, track) VALUES")
    class_values = []
    for c in classes:
        class_values.append(f"({c['class_id']}, '{c['class_name']}', '{c['grade']}', {c['head_teacher_id']}, '{c['track']}')")
    sql_parts.append(',\n'.join(class_values) + ';')
    
    # 生成学生基础数据（1000名学生，静态数据）
    students = []
    for i in range(1000):
        is_arts = random.random() < 0.4  # 40%文科生，60%理科生
        students.append({
            'student_id': i + 1,
            'name': generate_name(),
            'student_no': generate_student_no(i + 1),
            'track': '文科' if is_arts else '理科',
            'ability': random.uniform(0.5, 1.0),
            'is_arts': is_arts
        })
    
    # 学生插入语句
    sql_parts.append("\n-- 插入学生数据（1000名学生）\nINSERT INTO students (name, student_no, track) VALUES")
    student_values = []
    for s in students:
        student_values.append(f"('{s['name']}', '{s['student_no']}', '{s['track']}')")
    sql_parts.append(',\n'.join(student_values) + ';')
    
    # 生成学生班级关系数据（每个学生6个学期）
    sql_parts.append("\n-- 插入学生班级关系数据\nINSERT INTO student_classes (student_id, class_id, semester) VALUES")
    sc_values = []
    
    semesters = ['高一上', '高一下', '高二上', '高二下', '高三上', '高三下']
    
    for s in students:
        for semester in semesters:
            # 根据学期和分科确定班级
            if semester == '高一上':
                # 不分科，随机分配到高一班级
                class_id = (s['student_id'] - 1) // 40 + 1
            elif semester in ['高一下', '高二上', '高二下']:
                if s['is_arts']:
                    # 文科生去文科班（班级26-35）
                    class_id = 26 + (s['student_id'] % 10)
                else:
                    # 理科生去理科班（班级26-40）
                    class_id = 26 + (s['student_id'] % 15)
            else:  # 高三
                if s['is_arts']:
                    # 文科生去文科班（班级66-75）
                    class_id = 66 + (s['student_id'] % 10)
                else:
                    # 理科生去理科班（班级51-65）
                    class_id = 51 + (s['student_id'] % 15)
            
            sc_values.append(f"({s['student_id']}, {class_id}, '{semester}')")
    
    sql_parts.append(',\n'.join(sc_values) + ';')
    
    # 生成成绩数据
    sql_parts.append("\n-- 插入成绩数据\nINSERT INTO scores (student_id, subject, score, full_score, semester, class_id) VALUES")
    score_values = []
    
    # 为每个学生跟踪上学期成绩（用于保持连续性）
    previous_scores = {}
    
    for s in students:
        for semester in semesters:
            # 根据学期确定科目
            if semester == '高一上':
                subject_list = SUBJECTS['高一上']
            else:
                subject_list = SUBJECTS['文科'] if s['is_arts'] else SUBJECTS['理科']
            
            # 确定当前班级
            if semester == '高一上':
                class_id = (s['student_id'] - 1) // 40 + 1
            elif semester in ['高一下', '高二上', '高二下']:
                if s['is_arts']:
                    class_id = 26 + (s['student_id'] % 10)
                else:
                    class_id = 26 + (s['student_id'] % 15)
            else:
                if s['is_arts']:
                    class_id = 66 + (s['student_id'] % 10)
                else:
                    class_id = 51 + (s['student_id'] % 15)
            
            for subject in subject_list:
                # 获取上学期该科目的成绩（用于保持连续性）
                key = f"{s['student_id']}_{subject}"
                base_score = previous_scores.get(key)
                
                # 生成成绩
                score = generate_score(s['ability'], subject, semester, s['is_arts'], base_score)
                
                # 更新上学期成绩
                previous_scores[key] = score
                
                score_values.append(f"({s['student_id']}, '{subject}', {score}, {FULL_SCORES[subject]}, '{semester}', {class_id})")
    
    sql_parts.append(',\n'.join(score_values) + ';')
    
    # 生成教师任课关系
    sql_parts.append("\n-- 插入教师任课数据\nINSERT INTO teacher_classes (teacher_id, class_id, subject) VALUES")
    tc_values = []
    
    for c in classes:
        grade = c['grade']
        
        if grade == '高一':
            subject_list = SUBJECTS['高一上']
        elif c['track'] == '文科':
            subject_list = SUBJECTS['文科']
        else:
            subject_list = SUBJECTS['理科']
        
        for subject in subject_list:
            available_teachers = [t for t in teachers if subject in t['subjects']]
            if available_teachers:
                teacher = random.choice(available_teachers)
                tc_values.append(f"({teacher['teacher_id']}, {c['class_id']}, '{subject}')")
    
    sql_parts.append(',\n'.join(tc_values) + ';')
    
    return '\n'.join(sql_parts)

if __name__ == '__main__':
    sql = generate_sql()
    
    with open('education_data.sql', 'w', encoding='utf-8-sig') as f:
        f.write(sql)
    
    print("SQL文件生成成功！")
    print("文件路径: education_data.sql")