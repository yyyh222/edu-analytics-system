from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql
import numpy as np
import pandas as pd

app = Flask(__name__)
CORS(app)

# 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',  # 替换为你的MySQL密码
    'database': 'edu_analytics'
}

# 数据库连接
def get_db_connection():
    conn = pymysql.connect(
        host=db_config['host'],
        user=db_config['user'],
        password=db_config['password'],
        db=db_config['database'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    return conn

# 测试API
@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({'message': 'Backend service is running'})

# 登录API
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    role = data.get('role')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM users WHERE username = %s AND password = %s AND role = %s"
            cursor.execute(sql, (username, password, role))
            user = cursor.fetchone()
            if user:
                return jsonify({'success': True, 'user': user})
            else:
                return jsonify({'success': False, 'message': '用户名、密码或角色错误'})
    finally:
        conn.close()

# 获取学生成绩API
@app.route('/api/student/scores', methods=['GET'])
def get_student_scores():
    student_id = request.args.get('student_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
            SELECT c.course_name, s.score, s.semester
            FROM scores s
            JOIN courses c ON s.course_id = c.id
            WHERE s.student_id = %s
            """
            cursor.execute(sql, (student_id,))
            scores = cursor.fetchall()
            return jsonify({'success': True, 'scores': scores})
    finally:
        conn.close()

# 获取教师班级数据API
@app.route('/api/teacher/courses', methods=['GET'])
def get_teacher_courses():
    teacher_id = request.args.get('teacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
            SELECT c.course_name, c.course_code, c.credits, 
                   COUNT(s.id) as student_count,
                   AVG(s.score) as avg_score
            FROM courses c
            LEFT JOIN scores s ON c.id = s.course_id
            WHERE c.teacher_id = %s
            GROUP BY c.id
            """
            cursor.execute(sql, (teacher_id,))
            courses = cursor.fetchall()
            return jsonify({'success': True, 'courses': courses})
    finally:
        conn.close()

# 获取管理员数据API
@app.route('/api/admin/dashboard', methods=['GET'])
def get_admin_dashboard():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 获取用户统计
            cursor.execute("SELECT role, COUNT(*) as count FROM users GROUP BY role")
            user_stats = cursor.fetchall()
            
            # 获取课程统计
            cursor.execute("SELECT COUNT(*) as count FROM courses")
            course_count = cursor.fetchone()['count']
            
            # 获取成绩统计
            cursor.execute("SELECT AVG(score) as avg_score FROM scores")
            avg_score = cursor.fetchone()['avg_score']
            
            return jsonify({
                'success': True,
                'user_stats': user_stats,
                'course_count': course_count,
                'avg_score': avg_score
            })
    finally:
        conn.close()

# 获取所有用户列表API
@app.route('/api/admin/users', methods=['GET'])
def get_all_users():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT id, username, role, name, created_at FROM users"
            cursor.execute(sql)
            users = cursor.fetchall()
            return jsonify({'success': True, 'users': users})
    finally:
        conn.close()

# 添加用户API
@app.route('/api/admin/users', methods=['POST'])
def add_user():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    role = data.get('role')
    name = data.get('name')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查用户名是否已存在
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '用户名已存在'})
            
            # 添加用户
            sql = "INSERT INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (username, password, role, name))
            conn.commit()
            return jsonify({'success': True, 'message': '用户添加成功'})
    finally:
        conn.close()

# 编辑用户API
@app.route('/api/admin/users/<int:user_id>', methods=['PUT'])
def edit_user(user_id):
    data = request.get_json()
    password = data.get('password')
    role = data.get('role')
    name = data.get('name')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查用户是否存在
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '用户不存在'})
            
            # 构建更新语句
            update_fields = []
            update_values = []
            
            if password:
                update_fields.append("password = %s")
                update_values.append(password)
            if role:
                update_fields.append("role = %s")
                update_values.append(role)
            if name:
                update_fields.append("name = %s")
                update_values.append(name)
            
            if update_fields:
                update_values.append(user_id)
                sql = f"UPDATE users SET {', '.join(update_fields)} WHERE id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '用户更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除用户API
@app.route('/api/admin/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查用户是否存在
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '用户不存在'})
            
            # 删除用户
            sql = "DELETE FROM users WHERE id = %s"
            cursor.execute(sql, (user_id,))
            conn.commit()
            return jsonify({'success': True, 'message': '用户删除成功'})
    finally:
        conn.close()

# 获取所有课程列表API
@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
            SELECT c.id, c.course_code, c.course_name, c.credits, 
                   u.name as teacher_name
            FROM courses c
            LEFT JOIN users u ON c.teacher_id = u.id
            """
            cursor.execute(sql)
            courses = cursor.fetchall()
            return jsonify({'success': True, 'courses': courses})
    finally:
        conn.close()

# 添加课程API
@app.route('/api/courses', methods=['POST'])
def add_course():
    data = request.get_json()
    course_code = data.get('course_code')
    course_name = data.get('course_name')
    credits = data.get('credits')
    teacher_id = data.get('teacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查课程代码是否已存在
            cursor.execute("SELECT * FROM courses WHERE course_code = %s", (course_code,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '课程代码已存在'})
            
            # 添加课程
            sql = "INSERT INTO courses (course_code, course_name, credits, teacher_id) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (course_code, course_name, credits, teacher_id))
            conn.commit()
            return jsonify({'success': True, 'message': '课程添加成功'})
    finally:
        conn.close()

# 编辑课程API
@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def edit_course(course_id):
    data = request.get_json()
    course_name = data.get('course_name')
    credits = data.get('credits')
    teacher_id = data.get('teacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查课程是否存在
            cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '课程不存在'})
            
            # 构建更新语句
            update_fields = []
            update_values = []
            
            if course_name:
                update_fields.append("course_name = %s")
                update_values.append(course_name)
            if credits:
                update_fields.append("credits = %s")
                update_values.append(credits)
            if teacher_id:
                update_fields.append("teacher_id = %s")
                update_values.append(teacher_id)
            
            if update_fields:
                update_values.append(course_id)
                sql = f"UPDATE courses SET {', '.join(update_fields)} WHERE id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '课程更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除课程API
@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查课程是否存在
            cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '课程不存在'})
            
            # 删除课程
            sql = "DELETE FROM courses WHERE id = %s"
            cursor.execute(sql, (course_id,))
            conn.commit()
            return jsonify({'success': True, 'message': '课程删除成功'})
    finally:
        conn.close()

# 获取课程成绩列表API
@app.route('/api/courses/<int:course_id>/scores', methods=['GET'])
def get_course_scores(course_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查课程是否存在
            cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '课程不存在'})
            
            # 获取课程成绩
            sql = """
            SELECT s.id, u.username, u.name as student_name, s.score, s.semester
            FROM scores s
            JOIN users u ON s.student_id = u.id
            WHERE s.course_id = %s
            """
            cursor.execute(sql, (course_id,))
            scores = cursor.fetchall()
            return jsonify({'success': True, 'scores': scores})
    finally:
        conn.close()

# 添加成绩API
@app.route('/api/scores', methods=['POST'])
def add_score():
    data = request.get_json()
    student_id = data.get('student_id')
    course_id = data.get('course_id')
    score = data.get('score')
    semester = data.get('semester')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学生是否存在
            cursor.execute("SELECT * FROM users WHERE id = %s AND role = 'student'", (student_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '学生不存在'})
            
            # 检查课程是否存在
            cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '课程不存在'})
            
            # 检查是否已存在成绩记录
            cursor.execute("SELECT * FROM scores WHERE student_id = %s AND course_id = %s AND semester = %s", 
                        (student_id, course_id, semester))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '该学生在该学期的成绩已存在'})
            
            # 添加成绩
            sql = "INSERT INTO scores (student_id, course_id, score, semester) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (student_id, course_id, score, semester))
            conn.commit()
            return jsonify({'success': True, 'message': '成绩添加成功'})
    finally:
        conn.close()

# 编辑成绩API
@app.route('/api/scores/<int:score_id>', methods=['PUT'])
def edit_score(score_id):
    data = request.get_json()
    score = data.get('score')
    semester = data.get('semester')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查成绩是否存在
            cursor.execute("SELECT * FROM scores WHERE id = %s", (score_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '成绩不存在'})
            
            # 构建更新语句
            update_fields = []
            update_values = []
            
            if score is not None:
                update_fields.append("score = %s")
                update_values.append(score)
            if semester:
                update_fields.append("semester = %s")
                update_values.append(semester)
            
            if update_fields:
                update_values.append(score_id)
                sql = f"UPDATE scores SET {', '.join(update_fields)} WHERE id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '成绩更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除成绩API
@app.route('/api/scores/<int:score_id>', methods=['DELETE'])
def delete_score(score_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查成绩是否存在
            cursor.execute("SELECT * FROM scores WHERE id = %s", (score_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '成绩不存在'})
            
            # 删除成绩
            sql = "DELETE FROM scores WHERE id = %s"
            cursor.execute(sql, (score_id,))
            conn.commit()
            return jsonify({'success': True, 'message': '成绩删除成功'})
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)