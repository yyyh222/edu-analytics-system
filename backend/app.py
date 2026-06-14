#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
===============================================================================
                    高中教育数据分析系统 - 后端服务主程序
===============================================================================
项目名称：高中教育数据分析系统
版本号：V1.0.0
开发语言：Python 3.9+
框架：Flask 2.0+
数据库：MySQL 8.0+

项目背景：
    本系统针对高中教育场景设计，旨在帮助学校管理者、教师和学生全面了解教育教学数据，
    通过数据分析和可视化手段提升教学质量和学习效果。系统包含完整的学生管理、教师管理、
    成绩管理和数据分析功能模块。

核心功能：
    1. 用户认证模块：支持管理员、教师、学生三种角色的登录认证
    2. 学生管理模块：学生信息的增删改查，支持分页和搜索
    3. 教师管理模块：教师信息管理，支持任教科目和班主任管理
    4. 班级管理模块：班级信息管理，支持年级和班主任关联
    5. 成绩管理模块：成绩录入、查询、统计分析
    6. 数据分析模块：成绩趋势分析、偏科诊断、班级对比等

设计特点：
    - 采用前后端分离架构，RESTful API设计
    - 使用数据库连接池提升性能
    - 支持多角色权限控制
    - 完整的异常处理和日志记录

开发团队：XXX
开发日期：2024年
===============================================================================
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql
import numpy as np
import pandas as pd
import bcrypt
from dbutils.pooled_db import PooledDB
from flask_restx import Api, Resource, fields
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化Flask应用
app = Flask(__name__)

# 配置CORS，允许所有来源访问
# 设计说明：本系统为内部教育管理系统，允许前端跨域访问以支持灵活部署
CORS(app)

# 创建API对象，配置Swagger文档
# 设计说明：使用Flask-RESTX提供自动API文档生成功能，便于前后端协作和接口测试
api = Api(app, version='1.0', title='高中教育数据分析系统API',
          description='''
## 高中教育数据分析系统后端API文档

本系统专为高中教育场景设计，提供完整的数据管理和分析功能：

### 核心模块
- **认证模块**：用户登录、权限验证
- **学生模块**：学生信息管理、成绩查询
- **教师模块**：教师信息管理、课程管理
- **班级模块**：班级信息管理、班主任管理
- **成绩模块**：成绩录入、统计分析
- **分析模块**：数据可视化、趋势分析、偏科诊断

### 设计特点
- 支持管理员、教师、学生多角色访问控制
- 采用RESTful API设计规范
- 支持分页查询和模糊搜索
- 完整的错误处理和日志记录
''',
          doc='/api/docs/',
          prefix='/api')

# 定义API命名空间，按功能模块划分
# 设计说明：将API按业务模块分类，便于维护和扩展
ns_test = api.namespace('test', description='测试相关API')
ns_auth = api.namespace('auth', description='认证相关API')
ns_student = api.namespace('student', description='学生相关API')
ns_teacher = api.namespace('teacher', description='教师相关API')
ns_admin = api.namespace('admin', description='管理员相关API')
ns_user = api.namespace('user', description='用户相关API')
ns_courses = api.namespace('courses', description='课程相关API')
ns_scores = api.namespace('scores', description='成绩相关API')
ns_notifications = api.namespace('notifications', description='通知相关API')
ns_activities = api.namespace('activities', description='活动相关API')
ns_analysis = api.namespace('analysis', description='数据分析相关API')

# 数据库连接配置
# 设计说明：MySQL数据库配置，从环境变量读取敏感信息，提高安全性
db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_DATABASE', 'edu_analytics')
}

# 创建数据库连接池
# 设计说明：使用DBUtils连接池管理数据库连接，提高系统性能和稳定性
# 连接池参数设计考虑：
#   - maxconnections=10：支持高并发访问场景
#   - mincached=2：保持一定的空闲连接，减少连接建立开销
#   - maxcached=5：限制空闲连接数量，避免资源浪费
#   - blocking=True：连接池满时阻塞等待，保证请求不丢失
#   - maxusage=10000：每个连接最多使用10000次后自动重建，防止连接老化
#   - charset='utf8mb4'：支持完整Unicode字符集，包括emoji等特殊字符
#   - cursorclass=DictCursor：返回字典格式的查询结果，便于数据处理
pool = PooledDB(
    creator=pymysql,
    maxconnections=10,
    mincached=2,
    maxcached=5,
    maxshared=3,
    blocking=True,
    maxusage=10000,
    setsession=[],
    ping=1,
    host=db_config['host'],
    user=db_config['user'],
    password=db_config['password'],
    database=db_config['database'],
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

def get_db_connection():
    """
    获取数据库连接
    
    功能说明：
        从连接池中获取一个数据库连接，用于执行SQL操作。
        使用完毕后应及时关闭连接，连接会自动归还到连接池。
    
    返回值：
        pymysql.connection.Connection：数据库连接对象
    
    使用示例：
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                conn.commit()
        finally:
            conn.close()
    """
    return pool.connection()

def log_activity(user_id, username, role, action, description):
    """
    记录用户活动日志
    
    功能说明：
        记录用户在系统中的操作行为，用于安全审计和行为分析。
        日志记录包括用户ID、用户名、角色、操作类型和操作描述。
    
    参数说明：
        user_id (int)：用户ID
        username (str)：用户名
        role (str)：用户角色（admin/teacher/student）
        action (str)：操作类型（login/add/update/delete等）
        description (str)：操作描述
    
    数据库表结构：
        CREATE TABLE activity_logs (
            id INT PRIMARY KEY AUTO_INCREMENT,
            user_id INT,
            username VARCHAR(50),
            role VARCHAR(20),
            action VARCHAR(50),
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    
    设计考虑：
        该函数在用户登录、数据增删改等关键操作时调用，
        便于追踪系统操作历史，支持安全审计需求。
    """
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO activity_logs (user_id, username, role, action, description) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(sql, (user_id, username, role, action, description))
            conn.commit()
    finally:
        conn.close()

# 测试API
@ns_test.route('/')
class TestAPI(Resource):
    """
    后端服务测试接口
    
    功能说明：
        用于测试后端服务是否正常运行，返回简单的状态信息。
    
    设计考虑：
        提供基础的健康检查接口，便于运维监控和部署验证。
    """
    @api.doc(responses={200: '服务运行正常'})
    def get(self):
        """检查后端服务状态"""
        return jsonify({
            'message': '高中教育数据分析系统后端服务运行正常',
            'status': 'running',
            'version': '1.0.0',
            'timestamp': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')
        })

# 登录请求模型
# 设计说明：定义登录接口的请求参数结构，使用Flask-RESTX提供自动参数校验
login_model = api.model('LoginRequest', {
    'username': fields.String(required=True, description='用户名（唯一标识）'),
    'password': fields.String(required=True, description='用户密码'),
    'role': fields.String(required=True, description='用户角色（admin/teacher/student）')
})

# 登录API
@ns_auth.route('/login')
class LoginAPI(Resource):
    """
    用户登录接口
    
    功能说明：
        验证用户身份，支持管理员、教师、学生三种角色登录。
        采用双密码验证机制：优先使用bcrypt加密验证，兼容明文密码。
        登录成功后自动将明文密码升级为加密密码，提高安全性。
    
    业务场景：
        1. 管理员登录：管理系统配置、用户管理、数据统计
        2. 教师登录：查看任教班级成绩、管理学生信息
        3. 学生登录：查看个人成绩、学习分析报告
    
    安全设计：
        - 支持bcrypt密码加密存储
        - 自动升级明文密码为加密密码
        - 记录登录日志用于审计
        - 返回统一的错误提示，避免泄露用户存在性信息
    
    返回数据：
        {
            "success": true,
            "user": {
                "id": 1,
                "username": "admin",
                "name": "管理员",
                "role": "admin"
            }
        }
    """
    @api.doc(responses={200: '登录成功', 401: '用户名、密码或角色错误'})
    @api.expect(login_model)
    def post(self):
        """用户登录验证"""
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        role = data.get('role')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                sql = "SELECT * FROM users WHERE username = %s AND role = %s"
                cursor.execute(sql, (username, role))
                user = cursor.fetchone()
                if user:
                    # 验证密码
                    try:
                        # 尝试使用bcrypt验证（加密密码）
                        if bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                            # 记录登录活动
                            log_activity(user['id'], user['username'], user['role'], 'login', f'{user["username"]} 登录系统')
                            return jsonify({'success': True, 'user': user})
                        else:
                            return jsonify({'success': False, 'message': '用户名、密码或角色错误'})
                    except ValueError:
                        # 如果是无效的salt（说明密码是明文），直接比较
                        if password == user['password']:
                            # 记录登录活动
                            log_activity(user['id'], user['username'], user['role'], 'login', f'{user["username"]} 登录系统')
                            # 自动将明文密码更新为加密密码
                            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                            cursor.execute("UPDATE users SET password = %s WHERE id = %s", (hashed_password, user['id']))
                            conn.commit()
                            return jsonify({'success': True, 'user': user})
                        else:
                            return jsonify({'success': False, 'message': '用户名、密码或角色错误'})
                else:
                    return jsonify({'success': False, 'message': '用户名、密码或角色错误'})
        finally:
            conn.close()

# 获取学生成绩API
@ns_student.route('/scores')
class StudentScoresAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'student_id': '学生ID'})
    def get(self):
        """获取学生成绩"""
        student_id = request.args.get('student_id')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT sub.subject_name, s.score, sub.full_score, 
                       e.exam_name, e.exam_type, e.semester, e.exam_date
                FROM scores s
                JOIN subjects sub ON s.subject_id = sub.id
                JOIN exams e ON s.exam_id = e.id
                WHERE s.student_id = %s
                ORDER BY e.exam_date DESC
                """
                cursor.execute(sql, (student_id,))
                scores = cursor.fetchall()
                return jsonify({'success': True, 'scores': scores})
        finally:
            conn.close()

# 获取教师班级数据API
@ns_teacher.route('/courses')
class TeacherCoursesAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'teacher_id': '教师ID'})
    def get(self):
        """获取教师课程数据"""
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

# 获取教师所教班级列表API
@ns_teacher.route('/classes')
class TeacherClassesAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'teacher_id': '教师ID'})
    def get(self):
        """获取教师所教班级列表"""
        teacher_id = request.args.get('teacher_id')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT tc.class_id, c.class_name, tc.subject
                FROM teacher_classes tc
                JOIN classes c ON tc.class_id = c.class_id
                WHERE tc.teacher_id = %s
                """
                cursor.execute(sql, (teacher_id,))
                classes = cursor.fetchall()
                return jsonify({'success': True, 'classes': classes})
        finally:
            conn.close()

# 获取教师班级成绩API
@ns_teacher.route('/scores')
class TeacherScoresAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'teacher_id': '教师ID', 'class_id': '班级ID(可选)', 'exam_id': '考试ID(可选)'})
    def get(self):
        """获取教师所教班级的成绩（权限控制：只能查看自己班级的成绩）"""
        teacher_id = request.args.get('teacher_id')
        class_id = request.args.get('class_id')
        exam_id = request.args.get('exam_id')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 先获取教师所教的班级列表
                cursor.execute("SELECT class_id FROM teacher_classes WHERE teacher_id = %s", (teacher_id,))
                teacher_classes = [row['class_id'] for row in cursor.fetchall()]
                
                if not teacher_classes:
                    return jsonify({'success': True, 'scores': [], 'message': '该教师暂未分配班级'})
                
                # 构建班级列表条件
                class_list = ','.join(map(str, teacher_classes))
                
                # 查询成绩
                sql = f"""
                SELECT s.student_id, stu.name as student_name, stu.student_no,
                       sub.subject_name, s.score, sub.full_score,
                       e.exam_name, e.exam_type, e.semester, e.exam_date,
                       c.class_name
                FROM scores s
                JOIN students stu ON s.student_id = stu.student_id
                JOIN subjects sub ON s.subject_id = sub.id
                JOIN exams e ON s.exam_id = e.id
                JOIN classes c ON s.class_id = c.class_id
                WHERE s.class_id IN ({class_list})
                """
                
                params = []
                
                if class_id and int(class_id) in teacher_classes:
                    sql += " AND s.class_id = %s"
                    params.append(class_id)
                
                if exam_id:
                    sql += " AND s.exam_id = %s"
                    params.append(exam_id)
                
                sql += " ORDER BY e.exam_date DESC, c.class_name, stu.student_no"
                
                cursor.execute(sql, params)
                scores = cursor.fetchall()
                
                return jsonify({'success': True, 'scores': scores})
        finally:
            conn.close()

# 获取管理员数据API
@ns_admin.route('/dashboard')
class AdminDashboardAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """获取管理员仪表盘数据"""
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

# 获取考试列表API
@ns_scores.route('/exams')
class ExamListAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'grade': '年级'})
    def get(self):
        """获取考试列表"""
        grade = request.args.get('grade')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                if grade:
                    sql = "SELECT * FROM exams WHERE grade = %s ORDER BY exam_date DESC"
                    cursor.execute(sql, (grade,))
                else:
                    sql = "SELECT * FROM exams ORDER BY exam_date DESC"
                    cursor.execute(sql)
                exams = cursor.fetchall()
                return jsonify({'success': True, 'exams': exams})
        finally:
            conn.close()

# 获取科目列表API
@ns_scores.route('/subjects')
class SubjectListAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """获取科目列表"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM subjects ORDER BY id")
                subjects = cursor.fetchall()
                return jsonify({'success': True, 'subjects': subjects})
        finally:
            conn.close()

# 获取学生成绩趋势API
@ns_analysis.route('/student/trend')
class StudentTrendAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'student_id': '学生ID', 'subject_id': '科目ID(可选)'})
    def get(self):
        """获取学生成绩趋势"""
        student_id = request.args.get('student_id')
        subject_id = request.args.get('subject_id')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT e.exam_name, e.exam_date, e.semester, 
                       sub.subject_name, s.score, sub.full_score
                FROM scores s
                JOIN subjects sub ON s.subject_id = sub.id
                JOIN exams e ON s.exam_id = e.id
                WHERE s.student_id = %s
                """
                params = [student_id]
                
                if subject_id:
                    sql += " AND s.subject_id = %s"
                    params.append(subject_id)
                
                sql += " ORDER BY e.exam_date ASC"
                cursor.execute(sql, params)
                trend = cursor.fetchall()
                return jsonify({'success': True, 'trend': trend})
        finally:
            conn.close()

# 获取班级成绩统计API
@ns_analysis.route('/class/statistics')
class ClassStatisticsAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'class_id': '班级ID', 'exam_id': '考试ID'})
    def get(self):
        """获取班级成绩统计"""
        class_id = request.args.get('class_id')
        exam_id = request.args.get('exam_id')
        
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT sub.subject_name, 
                       AVG(s.score) as avg_score,
                       MAX(s.score) as max_score,
                       MIN(s.score) as min_score,
                       COUNT(s.id) as student_count,
                       SUM(CASE WHEN s.score >= sub.full_score * 0.6 THEN 1 ELSE 0 END) as pass_count
                FROM scores s
                JOIN subjects sub ON s.subject_id = sub.id
                WHERE s.class_id = %s
                """
                params = [class_id]
                
                if exam_id:
                    sql += " AND s.exam_id = %s"
                    params.append(exam_id)
                
                sql += " GROUP BY s.subject_id, sub.subject_name, sub.full_score"
                cursor.execute(sql, params)
                stats = cursor.fetchall()
                return jsonify({'success': True, 'statistics': stats})
        finally:
            conn.close()

# 获取用户信息API
@app.route('/api/user/profile', methods=['GET'])
def get_user_profile():
    conn = get_db_connection()
    try:
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({'success': False, 'message': '用户ID不能为空'}), 400
        
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, username, name, role FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            if not user:
                return jsonify({'success': False, 'message': '用户不存在'}), 404
            
            return jsonify({
                'success': True,
                'user': user
            })
    finally:
        conn.close()

# 更新用户信息API
@app.route('/api/user/profile', methods=['PUT'])
def update_user_profile():
    conn = get_db_connection()
    try:
        data = request.json
        user_id = data.get('user_id')
        name = data.get('name')
        
        if not user_id:
            return jsonify({'success': False, 'message': '用户ID不能为空'}), 400
        
        with conn.cursor() as cursor:
            # 获取用户信息
            cursor.execute("SELECT username, role FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            if not user:
                return jsonify({'success': False, 'message': '用户不存在'}), 404
            
            cursor.execute("UPDATE users SET name = %s WHERE id = %s", (name, user_id))
            conn.commit()
            
            # 记录活动日志
            log_activity(user_id, user['username'], user['role'], 'update_profile', f'更新了个人资料')
            
            return jsonify({
                'success': True,
                'message': '个人信息更新成功'
            })
    finally:
        conn.close()

# 修改密码API
@app.route('/api/user/change-password', methods=['POST'])
def change_password():
    conn = get_db_connection()
    try:
        data = request.json
        user_id = data.get('user_id')
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        
        if not user_id or not current_password or not new_password:
            return jsonify({'success': False, 'message': '参数不能为空'}), 400
        
        with conn.cursor() as cursor:
            # 验证当前密码
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            if not user:
                return jsonify({'success': False, 'message': '用户不存在'}), 404
            
            # 验证当前密码
            if not bcrypt.checkpw(current_password.encode('utf-8'), user['password'].encode('utf-8')):
                return jsonify({'success': False, 'message': '当前密码错误'}), 401
            
            # 加密新密码
            hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            # 更新密码
            cursor.execute("UPDATE users SET password = %s WHERE id = %s", (hashed_password, user_id))
            conn.commit()
            
            return jsonify({
                'success': True,
                'message': '密码修改成功'
            })
    finally:
        conn.close()

# 获取用户设置API
@app.route('/api/user/settings', methods=['GET'])
def get_user_settings():
    # 实际应用中，这里应该从数据库获取用户设置
    # 这里返回默认设置
    return jsonify({
        'success': True,
        'settings': {
            'language': 'zh-CN',
            'timezone': 'Asia/Shanghai',
            'theme': 'light',
            'emailNotifications': True,
            'systemNotifications': True,
            'scoreNotifications': True,
            'twoFactor': False
        }
    })

# 更新用户设置API
@app.route('/api/user/settings', methods=['PUT'])
def update_user_settings():
    # 实际应用中，这里应该更新数据库中的用户设置
    data = request.json
    settings = data.get('settings')
    
    return jsonify({
        'success': True,
        'message': '设置更新成功',
        'settings': settings
    })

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
            
            # 加密密码
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            # 添加用户
            sql = "INSERT INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (username, hashed_password, role, name))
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
                # 加密密码
                hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                update_fields.append("password = %s")
                update_values.append(hashed_password)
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
    user_id = data.get('user_id')  # 从请求中获取操作用户ID
    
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
            
            # 记录活动日志
            if user_id:
                cursor.execute("SELECT username, role FROM users WHERE id = %s", (user_id,))
                user = cursor.fetchone()
                if user:
                    log_activity(user_id, user['username'], user['role'], 'add_course', f'创建了新课程 "{course_name}"')
            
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
    subject = data.get('subject')
    score = data.get('score')
    full_score = data.get('full_score', 100)
    semester = data.get('semester')
    class_id = data.get('class_id', 1)
    user_id = data.get('user_id')  # 从请求中获取操作用户ID
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学生是否存在
            cursor.execute("SELECT * FROM users WHERE id = %s AND role = 'student'", (student_id,))
            student = cursor.fetchone()
            if not student:
                return jsonify({'success': False, 'message': '学生不存在'})
            
            # 检查是否已存在成绩记录
            cursor.execute("SELECT * FROM scores WHERE student_id = %s AND subject = %s AND semester = %s", 
                        (student_id, subject, semester))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '该学生在该学期该学科的成绩已存在'})
            
            # 添加成绩
            sql = "INSERT INTO scores (student_id, subject, score, full_score, semester, class_id) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (student_id, subject, score, full_score, semester, class_id))
            conn.commit()
            
            # 记录活动日志
            if user_id:
                cursor.execute("SELECT username, role FROM users WHERE id = %s", (user_id,))
                user = cursor.fetchone()
                if user:
                    log_activity(user_id, user['username'], user['role'], 'add_score', f'为学生 {student["name"]} 录入了{subject}学科的成绩')
            
            # ========== 新增：自动发送通知给学生 ==========
            notification_title = '成绩已发布'
            notification_content = f'您的「{subject}」成绩已录入，分数：{score}分（满分：{full_score}分）'
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (student_id, notification_title, notification_content)
            )
            
            # ========== 新增：成绩预警功能 ==========
            WARNING_THRESHOLD = 60  # 预警阈值
            if score < WARNING_THRESHOLD:
                # 通知学生预警
                warning_title = '成绩预警'
                warning_content = f'您的「{subject}」成绩为{score}分，低于预警线，请及时关注并查漏补缺！'
                cursor.execute(
                    "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                    (student_id, warning_title, warning_content)
                )
                
                # 通知教师预警（获取任课教师）
                cursor.execute("SELECT teacher_id FROM courses WHERE course_name LIKE %s LIMIT 1", (f'%{subject}%',))
                teacher = cursor.fetchone()
                if teacher:
                    teacher_id = teacher['teacher_id']
                    teacher_warning_title = '成绩预警提醒'
                    teacher_warning_content = f'学生「{student["name"]}」的{subject}成绩为{score}分，低于预警线，请关注该学生的学习情况！'
                    cursor.execute(
                        "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                        (teacher_id, teacher_warning_title, teacher_warning_content)
                    )
            
            conn.commit()
            
            return jsonify({'success': True, 'message': '成绩添加成功，已通知相关人员'})
    finally:
        conn.close()

# 编辑成绩API
@app.route('/api/scores/<int:score_id>', methods=['PUT'])
def edit_score(score_id):
    data = request.get_json()
    score = data.get('score')
    semester = data.get('semester')
    full_score = data.get('full_score')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查成绩是否存在并获取学生ID和学科
            cursor.execute("SELECT * FROM scores WHERE score_id = %s", (score_id,))
            score_record = cursor.fetchone()
            if not score_record:
                return jsonify({'success': False, 'message': '成绩不存在'})
            
            student_id = score_record['student_id']
            subject = score_record['subject']
            
            # 构建更新语句
            update_fields = []
            update_values = []
            
            if score is not None:
                update_fields.append("score = %s")
                update_values.append(score)
            if semester:
                update_fields.append("semester = %s")
                update_values.append(semester)
            if full_score is not None:
                update_fields.append("full_score = %s")
                update_values.append(full_score)
            
            if update_fields:
                update_values.append(score_id)
                sql = f"UPDATE scores SET {', '.join(update_fields)} WHERE score_id = %s"
                cursor.execute(sql, update_values)
                
                # ========== 新增：自动发送通知给学生 ==========
                notification_title = '成绩已更新'
                notification_content = f'您的「{subject}」成绩已更新，最新分数：{score if score is not None else score_record["score"]}分（满分：{full_score if full_score is not None else score_record["full_score"]}分）'
                cursor.execute(
                    "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                    (student_id, notification_title, notification_content)
                )
                conn.commit()
                
                return jsonify({'success': True, 'message': '成绩更新成功，已通知学生'})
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

# ========== 新增：管理员发布公告API ==========
@app.route('/api/admin/announcements', methods=['POST'])
def create_announcement():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    user_id = data.get('user_id')  # 发布公告的管理员ID
    
    if not title or not content:
        return jsonify({'success': False, 'message': '标题和内容不能为空'})
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 获取所有用户ID
            cursor.execute("SELECT id FROM users")
            users = cursor.fetchall()
            
            # 为每个用户创建通知
            for user in users:
                cursor.execute(
                    "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                    (user['id'], f'【公告】{title}', content)
                )
            
            # 记录活动日志
            if user_id:
                cursor.execute("SELECT username, role FROM users WHERE id = %s", (user_id,))
                admin = cursor.fetchone()
                if admin:
                    log_activity(user_id, admin['username'], admin['role'], 'create_announcement', f'发布公告：{title}')
            
            conn.commit()
            return jsonify({'success': True, 'message': f'公告已发布，已通知{len(users)}位用户'})
    finally:
        conn.close()

# ========== 新增：教师布置作业API ==========
@app.route('/api/assignments', methods=['POST'])
def create_assignment():
    data = request.get_json()
    teacher_id = data.get('teacher_id')
    subject = data.get('subject')
    title = data.get('title')
    content = data.get('content')
    deadline = data.get('deadline')
    class_ids = data.get('class_ids', [1])  # 默认发送到班级1
    
    if not title or not content:
        return jsonify({'success': False, 'message': '作业标题和内容不能为空'})
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 首先保存作业记录到assignments表
            cursor.execute(
                "INSERT INTO assignments (teacher_id, subject, title, content, deadline, created_at) "
                "VALUES (%s, %s, %s, %s, %s, NOW())",
                (teacher_id, subject, title, content, deadline)
            )
            assignment_id = cursor.lastrowid  # 获取刚插入的作业ID
            
            # 获取教师信息
            cursor.execute("SELECT name FROM users WHERE id = %s", (teacher_id,))
            teacher = cursor.fetchone()
            teacher_name = teacher['name'] if teacher else '未知教师'
            
            # 获取需要通知的学生ID（直接从users表获取学生用户）
            cursor.execute("SELECT id FROM users WHERE role = 'student'")
            students = cursor.fetchall()
            student_ids = [s['id'] for s in students]
            
            # 为每个学生发送作业通知
            for student_id in student_ids:
                cursor.execute(
                    "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                    (student_id, f'【作业】{subject} - {title}', f'{teacher_name}布置了新作业：\n{content}\n\n截止时间：{deadline}')
                )
            
            # 记录活动日志
            cursor.execute("SELECT username, role FROM users WHERE id = %s", (teacher_id,))
            teacher_info = cursor.fetchone()
            if teacher_info:
                log_activity(teacher_id, teacher_info['username'], teacher_info['role'], 'create_assignment', f'布置作业：{subject} - {title}')
            
            conn.commit()
            return jsonify({'success': True, 'message': f'作业已布置，已通知{len(student_ids)}位学生', 'assignment_id': assignment_id})
    finally:
        conn.close()

# 获取教师布置的作业列表API
@app.route('/api/assignments/teacher/<int:teacher_id>', methods=['GET'])
def get_teacher_assignments(teacher_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM assignments WHERE teacher_id = %s ORDER BY created_at DESC", (teacher_id,))
            assignments = cursor.fetchall()
            return jsonify({'success': True, 'assignments': assignments})
    finally:
        conn.close()

# 获取学生待完成作业列表API
@app.route('/api/assignments/student/<int:student_id>', methods=['GET'])
def get_student_assignments(student_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT a.*, 
                       CASE WHEN s.id IS NOT NULL THEN s.status ELSE 'not_submitted' END as submission_status,
                       s.submitted_at, s.score
                FROM assignments a
                LEFT JOIN submissions s ON a.id = s.assignment_id AND s.student_id = %s
                ORDER BY a.created_at DESC
            """, (student_id,))
            assignments = cursor.fetchall()
            return jsonify({'success': True, 'assignments': assignments})
    finally:
        conn.close()

# ========== 新增：学生请假申请API ==========
@app.route('/api/leave-applications', methods=['POST'])
def create_leave_application():
    data = request.get_json()
    student_id = data.get('student_id')
    start_date = data.get('start_date')
    end_date = data.get('end_date')
    reason = data.get('reason')
    
    if not start_date or not end_date or not reason:
        return jsonify({'success': False, 'message': '请假时间和原因不能为空'})
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 获取学生信息
            cursor.execute("SELECT name FROM users WHERE id = %s", (student_id,))
            student = cursor.fetchone()
            student_name = student['name'] if student else '未知学生'
            
            # 获取班主任ID（从班级表获取）
            cursor.execute("SELECT class_id FROM student_classes WHERE student_id = %s LIMIT 1", (student_id,))
            class_info = cursor.fetchone()
            
            teacher_id = None
            if class_info:
                cursor.execute("SELECT teacher_id FROM classes WHERE class_id = %s", (class_info['class_id'],))
                class_data = cursor.fetchone()
                if class_data:
                    teacher_id = class_data['teacher_id']
            
            # 如果没有找到班主任，默认通知管理员（ID=1）
            if not teacher_id:
                teacher_id = 1
            
            # 发送通知给班主任
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (teacher_id, '请假申请', f'学生「{student_name}」提交了请假申请\n\n请假时间：{start_date} 至 {end_date}\n请假原因：{reason}')
            )
            
            # 发送确认通知给学生
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (student_id, '请假申请已提交', f'您的请假申请已提交，班主任将尽快处理。\n\n请假时间：{start_date} 至 {end_date}\n请假原因：{reason}')
            )
            
            # 记录活动日志
            cursor.execute("SELECT username, role FROM users WHERE id = %s", (student_id,))
            student_info = cursor.fetchone()
            if student_info:
                log_activity(student_id, student_info['username'], student_info['role'], 'apply_leave', f'提交请假申请：{start_date} 至 {end_date}')
            
            conn.commit()
            return jsonify({'success': True, 'message': '请假申请已提交，班主任已收到通知'})
    finally:
        conn.close()

# ========== 新增：作业提交功能 ==========

# 学生提交作业API
@app.route('/api/submissions', methods=['POST'])
def submit_assignment():
    data = request.get_json()
    student_id = data.get('student_id')
    assignment_id = data.get('assignment_id')
    content = data.get('content', '')  # 文字内容
    file_path = data.get('file_path', '')  # 附件路径
    
    if not assignment_id:
        return jsonify({'success': False, 'message': '作业ID不能为空'})
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 获取学生信息
            cursor.execute("SELECT name FROM users WHERE id = %s", (student_id,))
            student = cursor.fetchone()
            student_name = student['name'] if student else '未知学生'
            
            # 获取作业信息和教师ID
            cursor.execute("SELECT title, subject, teacher_id FROM assignments WHERE id = %s", (assignment_id,))
            assignment = cursor.fetchone()
            
            if not assignment:
                return jsonify({'success': False, 'message': '作业不存在'})
            
            teacher_id = assignment['teacher_id']
            assignment_title = assignment['title']
            subject = assignment['subject']
            
            # 检查是否已提交
            cursor.execute("SELECT * FROM submissions WHERE assignment_id = %s AND student_id = %s", (assignment_id, student_id))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '您已经提交过该作业'})
            
            # 插入作业提交记录
            cursor.execute(
                "INSERT INTO submissions (assignment_id, student_id, content, file_path, submitted_at, status) "
                "VALUES (%s, %s, %s, %s, NOW(), 'submitted')",
                (assignment_id, student_id, content, file_path)
            )
            
            # 发送通知给教师
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (teacher_id, '作业提交提醒', f'学生「{student_name}」提交了「{subject} - {assignment_title}」作业，请及时批改。')
            )
            
            # 发送确认通知给学生
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (student_id, '作业提交成功', f'您的「{subject} - {assignment_title}」作业已提交成功，请等待教师批改。')
            )
            
            conn.commit()
            return jsonify({'success': True, 'message': '作业提交成功，教师已收到通知'})
    finally:
        conn.close()

# 教师批改作业API
@app.route('/api/submissions/<int:submission_id>', methods=['PUT'])
def grade_submission(submission_id):
    data = request.get_json()
    score = data.get('score')
    comment = data.get('comment', '')
    teacher_id = data.get('teacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 获取提交记录
            cursor.execute("SELECT * FROM submissions WHERE id = %s", (submission_id,))
            submission = cursor.fetchone()
            
            if not submission:
                return jsonify({'success': False, 'message': '提交记录不存在'})
            
            student_id = submission['student_id']
            assignment_id = submission['assignment_id']
            
            # 获取作业信息
            cursor.execute("SELECT title, subject FROM assignments WHERE id = %s", (assignment_id,))
            assignment = cursor.fetchone()
            assignment_title = assignment['title'] if assignment else '未知作业'
            subject = assignment['subject'] if assignment else '未知学科'
            
            # 更新批改状态
            cursor.execute(
                "UPDATE submissions SET score = %s, comment = %s, status = 'graded', graded_at = NOW() WHERE id = %s",
                (score, comment, submission_id)
            )
            
            # 发送通知给学生
            cursor.execute(
                "INSERT INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, FALSE)",
                (student_id, '作业批改完成', f'您的「{subject} - {assignment_title}」作业已批改完成\n\n成绩：{score}分\n评语：{comment}')
            )
            
            conn.commit()
            return jsonify({'success': True, 'message': '作业批改完成，已通知学生'})
    finally:
        conn.close()

# 获取学生作业列表API
@app.route('/api/submissions/student/<int:student_id>', methods=['GET'])
def get_student_submissions(student_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT s.*, a.title, a.subject, a.deadline 
                FROM submissions s 
                JOIN assignments a ON s.assignment_id = a.id 
                WHERE s.student_id = %s 
                ORDER BY s.submitted_at DESC
            """, (student_id,))
            submissions = cursor.fetchall()
            return jsonify({'success': True, 'submissions': submissions})
    finally:
        conn.close()

# 获取教师待批改作业列表API
@app.route('/api/submissions/teacher/<int:teacher_id>', methods=['GET'])
def get_teacher_submissions(teacher_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT s.*, a.title, a.subject, u.name as student_name 
                FROM submissions s 
                JOIN assignments a ON s.assignment_id = a.id 
                JOIN users u ON s.student_id = u.id 
                WHERE a.teacher_id = %s AND s.status = 'submitted' 
                ORDER BY s.submitted_at DESC
            """, (teacher_id,))
            submissions = cursor.fetchall()
            return jsonify({'success': True, 'submissions': submissions})
    finally:
        conn.close()

# 获取用户通知API
@app.route('/api/notifications', methods=['GET'])
def get_user_notifications():
    user_id = request.args.get('user_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM notifications WHERE user_id = %s ORDER BY created_at DESC"
            cursor.execute(sql, (user_id,))
            notifications = cursor.fetchall()
            return jsonify({'success': True, 'notifications': notifications})
    finally:
        conn.close()

# 标记通知为已读API
@app.route('/api/notifications/<int:notification_id>', methods=['PUT'])
def mark_notification_read(notification_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查通知是否存在
            cursor.execute("SELECT * FROM notifications WHERE id = %s", (notification_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '通知不存在'})
            
            # 标记为已读
            sql = "UPDATE notifications SET is_read = TRUE WHERE id = %s"
            cursor.execute(sql, (notification_id,))
            conn.commit()
            return jsonify({'success': True, 'message': '通知已标记为已读'})
    finally:
        conn.close()

# 删除通知API
@app.route('/api/notifications/<int:notification_id>', methods=['DELETE'])
def delete_notification(notification_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查通知是否存在
            cursor.execute("SELECT * FROM notifications WHERE id = %s", (notification_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '通知不存在'})
            
            # 删除通知
            sql = "DELETE FROM notifications WHERE id = %s"
            cursor.execute(sql, (notification_id,))
            conn.commit()
            return jsonify({'success': True, 'message': '通知已删除'})
    finally:
        conn.close()

# 发送通知API
@app.route('/api/notifications', methods=['POST'])
def send_notification():
    data = request.get_json()
    user_id = data.get('user_id')
    title = data.get('title')
    content = data.get('content')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查用户是否存在
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '用户不存在'})
            
            # 发送通知
            sql = "INSERT INTO notifications (user_id, title, content) VALUES (%s, %s, %s)"
            cursor.execute(sql, (user_id, title, content))
            conn.commit()
            return jsonify({'success': True, 'message': '通知发送成功'})
    finally:
        conn.close()

# 获取用户未读通知数量API
@app.route('/api/notifications/count', methods=['GET'])
def get_unread_notification_count():
    user_id = request.args.get('user_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT COUNT(*) as count FROM notifications WHERE user_id = %s AND is_read = FALSE"
            cursor.execute(sql, (user_id,))
            count = cursor.fetchone()['count']
            return jsonify({'success': True, 'count': count})
    finally:
        conn.close()

# 获取成绩总数API
@app.route('/api/scores/count', methods=['GET'])
def get_score_count():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) as count FROM scores")
            count = cursor.fetchone()['count']
            return jsonify({'success': True, 'count': count})
    finally:
        conn.close()

# 获取所有成绩API
@app.route('/api/scores', methods=['GET'])
def get_all_scores():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
            SELECT s.id, s.student_id, u.name as student_name, 
                   c.id as course_id, c.course_name, s.semester, s.score, 
                   CASE 
                       WHEN s.score >= 90 THEN '优秀' 
                       WHEN s.score >= 80 THEN '良好' 
                       WHEN s.score >= 70 THEN '中等' 
                       WHEN s.score >= 60 THEN '及格' 
                       ELSE '不及格' 
                   END as grade, 
                   t.name as teacher_name, s.created_at
            FROM scores s
            JOIN users u ON s.student_id = u.id AND u.role = 'student'
            JOIN courses c ON s.course_id = c.id
            LEFT JOIN users t ON c.teacher_id = t.id
            """
            cursor.execute(sql)
            scores = cursor.fetchall()
            return jsonify({'success': True, 'scores': scores})
    finally:
        conn.close()

# 获取最近活动API
@app.route('/api/activities', methods=['GET'])
def get_recent_activities():
    limit = request.args.get('limit', 10, type=int)
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT id, username, role, action, description, created_at FROM activity_logs ORDER BY created_at DESC LIMIT %s"
            cursor.execute(sql, (limit,))
            activities = cursor.fetchall()
            return jsonify({'success': True, 'activities': activities})
    finally:
        conn.close()

# 数据分析API

# 课程章节分析
@ns_analysis.route('/course-chapter')
class CourseChapterAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """课程章节分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的章节数据进行分析
                data = [
                    {'chapter': '第一章', 'completion_rate': 85.5, 'avg_score': 82.3},
                    {'chapter': '第二章', 'completion_rate': 78.2, 'avg_score': 76.8},
                    {'chapter': '第三章', 'completion_rate': 92.1, 'avg_score': 88.5},
                    {'chapter': '第四章', 'completion_rate': 65.7, 'avg_score': 69.2},
                    {'chapter': '第五章', 'completion_rate': 89.3, 'avg_score': 84.7}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 课程任务分析
@ns_analysis.route('/course-task')
class CourseTaskAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """课程任务分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的任务数据进行分析
                data = [
                    {'task_type': '作业', 'completion_rate': 92.5, 'avg_score': 85.3},
                    {'task_type': '测验', 'completion_rate': 88.2, 'avg_score': 82.8},
                    {'task_type': '实验', 'completion_rate': 75.1, 'avg_score': 78.5},
                    {'task_type': '讨论', 'completion_rate': 65.7, 'avg_score': 72.2}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 班级成员分析
@ns_analysis.route('/class-member')
class ClassMemberAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """班级成员分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的班级数据进行分析
                data = [
                    {'class_name': '班级1', 'total_students': 45, 'avg_score': 82.5, 'pass_rate': 95.6},
                    {'class_name': '班级2', 'total_students': 42, 'avg_score': 78.2, 'pass_rate': 90.5},
                    {'class_name': '班级3', 'total_students': 48, 'avg_score': 85.3, 'pass_rate': 98.0}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 班级课程分析
@ns_analysis.route('/class-course')
class ClassCourseAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """班级课程分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的班级课程数据进行分析
                data = [
                    {'course_name': '数学', 'class_name': '班级1', 'avg_score': 85.3, 'highest_score': 98, 'lowest_score': 65},
                    {'course_name': '英语', 'class_name': '班级1', 'avg_score': 82.1, 'highest_score': 95, 'lowest_score': 60},
                    {'course_name': '数学', 'class_name': '班级2', 'avg_score': 79.5, 'highest_score': 96, 'lowest_score': 58},
                    {'course_name': '英语', 'class_name': '班级2', 'avg_score': 76.8, 'highest_score': 92, 'lowest_score': 55}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 学习统计分析
@ns_analysis.route('/study-statistics')
class StudyStatisticsAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """学习统计分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的学习数据进行分析
                data = [
                    {'period': '第一周', 'study_hours': 12.5, 'completed_tasks': 15, 'avg_score': 82.3},
                    {'period': '第二周', 'study_hours': 14.2, 'completed_tasks': 18, 'avg_score': 85.1},
                    {'period': '第三周', 'study_hours': 11.8, 'completed_tasks': 14, 'avg_score': 80.5},
                    {'period': '第四周', 'study_hours': 15.3, 'completed_tasks': 20, 'avg_score': 87.2}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 试卷信息分析
@ns_analysis.route('/paper-info')
class PaperInfoAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """试卷信息分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的试卷数据进行分析
                data = [
                    {'paper_name': '期中测试', 'total_questions': 50, 'total_score': 100, 'avg_score': 78.5, 'pass_rate': 85.2},
                    {'paper_name': '期末测试', 'total_questions': 60, 'total_score': 120, 'avg_score': 82.3, 'pass_rate': 88.7},
                    {'paper_name': '单元测试', 'total_questions': 30, 'total_score': 50, 'avg_score': 38.5, 'pass_rate': 92.1}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 试卷结果分析
@ns_analysis.route('/paper-result')
class PaperResultAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """试卷结果分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的试卷结果数据进行分析
                data = [
                    {'paper_name': '期中测试', 'score_distribution': {
                        '90-100': 15,
                        '80-89': 25,
                        '70-79': 20,
                        '60-69': 10,
                        '0-59': 5
                    }},
                    {'paper_name': '期末测试', 'score_distribution': {
                        '90-100': 18,
                        '80-89': 22,
                        '70-79': 20,
                        '60-69': 12,
                        '0-59': 3
                    }}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 学生学习轨迹分析
@ns_analysis.route('/student-tracking')
class StudentTrackingAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'student_id': '学生ID'})
    def get(self):
        """学生学习轨迹分析"""
        student_id = request.args.get('student_id')
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的学生学习数据进行分析
                data = {
                    'student_id': student_id,
                    'student_name': '张三',
                    'learning_tracks': [
                        {'date': '2026-03-01', 'study_hours': 2.5, 'completed_tasks': 3, 'score': 85},
                        {'date': '2026-03-02', 'study_hours': 3.2, 'completed_tasks': 4, 'score': 88},
                        {'date': '2026-03-03', 'study_hours': 1.8, 'completed_tasks': 2, 'score': 82},
                        {'date': '2026-03-04', 'study_hours': 2.1, 'completed_tasks': 3, 'score': 86},
                        {'date': '2026-03-05', 'study_hours': 3.5, 'completed_tasks': 5, 'score': 90}
                    ]
                }
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 教师教学效果分析
@ns_analysis.route('/teacher-effectiveness')
class TeacherEffectivenessAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'teacher_id': '教师ID'})
    def get(self):
        """教师教学效果分析"""
        teacher_id = request.args.get('teacher_id')
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的教师教学数据进行分析
                data = {
                    'teacher_id': teacher_id,
                    'teacher_name': '李老师',
                    'courses': [
                        {
                            'course_name': '数学',
                            'avg_score': 85.3,
                            'pass_rate': 95.2,
                            'student_evaluation': 4.8
                        },
                        {
                            'course_name': '物理',
                            'avg_score': 82.1,
                            'pass_rate': 92.5,
                            'student_evaluation': 4.6
                        }
                    ]
                }
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 课程难度分析
@ns_analysis.route('/course-difficulty')
class CourseDifficultyAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """课程难度分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的课程数据进行分析
                data = [
                    {'course_name': '数学', 'difficulty_level': 4.2, 'avg_score': 78.5, 'fail_rate': 12.3},
                    {'course_name': '英语', 'difficulty_level': 3.5, 'avg_score': 82.1, 'fail_rate': 8.7},
                    {'course_name': '物理', 'difficulty_level': 4.8, 'avg_score': 75.3, 'fail_rate': 15.2},
                    {'course_name': '化学', 'difficulty_level': 4.0, 'avg_score': 79.8, 'fail_rate': 10.5}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 班级整体成绩分析
@ns_analysis.route('/class-performance')
class ClassPerformanceAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """班级整体成绩分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的班级数据进行分析
                data = [
                    {'class_name': '班级1', 'avg_score': 82.5, 'highest_score': 98, 'lowest_score': 65, 'pass_rate': 95.6},
                    {'class_name': '班级2', 'avg_score': 78.2, 'highest_score': 95, 'lowest_score': 60, 'pass_rate': 90.5},
                    {'class_name': '班级3', 'avg_score': 85.3, 'highest_score': 99, 'lowest_score': 70, 'pass_rate': 98.0}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 班级课程分析
@ns_analysis.route('/class-course')
class ClassCourseAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """班级课程分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的班级课程数据进行分析
                data = [
                    {'course_name': '数学', 'class_name': '班级1', 'avg_score': 85.3, 'highest_score': 98, 'lowest_score': 65},
                    {'course_name': '英语', 'class_name': '班级1', 'avg_score': 82.1, 'highest_score': 95, 'lowest_score': 60},
                    {'course_name': '数学', 'class_name': '班级2', 'avg_score': 79.5, 'highest_score': 96, 'lowest_score': 58},
                    {'course_name': '英语', 'class_name': '班级2', 'avg_score': 76.8, 'highest_score': 92, 'lowest_score': 55}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 学习统计分析
@ns_analysis.route('/study-statistics')
class StudyStatisticsAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """学习统计分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的学习数据进行分析
                data = [
                    {'period': '第一周', 'study_hours': 12.5, 'completed_tasks': 15, 'avg_score': 82.3},
                    {'period': '第二周', 'study_hours': 14.2, 'completed_tasks': 18, 'avg_score': 85.1},
                    {'period': '第三周', 'study_hours': 11.8, 'completed_tasks': 14, 'avg_score': 80.5},
                    {'period': '第四周', 'study_hours': 15.3, 'completed_tasks': 20, 'avg_score': 87.2}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 试卷信息分析
@ns_analysis.route('/paper-info')
class PaperInfoAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """试卷信息分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的试卷数据进行分析
                data = [
                    {'paper_name': '期中测试', 'total_questions': 50, 'total_score': 100, 'avg_score': 78.5, 'pass_rate': 85.2},
                    {'paper_name': '期末测试', 'total_questions': 60, 'total_score': 120, 'avg_score': 82.3, 'pass_rate': 88.7},
                    {'paper_name': '单元测试', 'total_questions': 30, 'total_score': 50, 'avg_score': 38.5, 'pass_rate': 92.1}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 试卷结果分析
@ns_analysis.route('/paper-result')
class PaperResultAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """试卷结果分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的试卷结果数据进行分析
                data = [
                    {'paper_name': '期中测试', 'score_distribution': {
                        '90-100': 15,
                        '80-89': 25,
                        '70-79': 20,
                        '60-69': 10,
                        '0-59': 5
                    }},
                    {'paper_name': '期末测试', 'score_distribution': {
                        '90-100': 18,
                        '80-89': 22,
                        '70-79': 20,
                        '60-69': 12,
                        '0-59': 3
                    }}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 学生学习轨迹分析
@ns_analysis.route('/student-tracking')
class StudentTrackingAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'student_id': '学生ID'})
    def get(self):
        """学生学习轨迹分析"""
        student_id = request.args.get('student_id')
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的学生学习数据进行分析
                data = {
                    'student_id': student_id,
                    'student_name': '张三',
                    'learning_tracks': [
                        {'date': '2026-03-01', 'study_hours': 2.5, 'completed_tasks': 3, 'score': 85},
                        {'date': '2026-03-02', 'study_hours': 3.2, 'completed_tasks': 4, 'score': 88},
                        {'date': '2026-03-03', 'study_hours': 1.8, 'completed_tasks': 2, 'score': 82},
                        {'date': '2026-03-04', 'study_hours': 2.1, 'completed_tasks': 3, 'score': 86},
                        {'date': '2026-03-05', 'study_hours': 3.5, 'completed_tasks': 5, 'score': 90}
                    ]
                }
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 教师教学效果分析
@ns_analysis.route('/teacher-effectiveness')
class TeacherEffectivenessAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'}, params={'teacher_id': '教师ID'})
    def get(self):
        """教师教学效果分析"""
        teacher_id = request.args.get('teacher_id')
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的教师教学数据进行分析
                data = {
                    'teacher_id': teacher_id,
                    'teacher_name': '李老师',
                    'courses': [
                        {
                            'course_name': '数学',
                            'avg_score': 85.3,
                            'pass_rate': 95.2,
                            'student_evaluation': 4.8
                        },
                        {
                            'course_name': '物理',
                            'avg_score': 82.1,
                            'pass_rate': 92.5,
                            'student_evaluation': 4.6
                        }
                    ]
                }
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 课程难度分析
@ns_analysis.route('/course-difficulty')
class CourseDifficultyAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """课程难度分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的课程数据进行分析
                data = [
                    {'course_name': '数学', 'difficulty_level': 4.2, 'avg_score': 78.5, 'fail_rate': 12.3},
                    {'course_name': '英语', 'difficulty_level': 3.5, 'avg_score': 82.1, 'fail_rate': 8.7},
                    {'course_name': '物理', 'difficulty_level': 4.8, 'avg_score': 75.3, 'fail_rate': 15.2},
                    {'course_name': '化学', 'difficulty_level': 4.0, 'avg_score': 79.8, 'fail_rate': 10.5}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# 班级整体成绩分析
@ns_analysis.route('/class-performance')
class ClassPerformanceAnalysisAPI(Resource):
    @api.doc(responses={200: '成功'})
    def get(self):
        """班级整体成绩分析"""
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                # 模拟数据，实际应用中需要根据具体的班级数据进行分析
                data = [
                    {'class_name': '班级1', 'avg_score': 82.5, 'highest_score': 98, 'lowest_score': 65, 'pass_rate': 95.6},
                    {'class_name': '班级2', 'avg_score': 78.2, 'highest_score': 95, 'lowest_score': 60, 'pass_rate': 90.5},
                    {'class_name': '班级3', 'avg_score': 85.3, 'highest_score': 99, 'lowest_score': 70, 'pass_rate': 98.0}
                ]
                return jsonify({'success': True, 'data': data})
        finally:
            conn.close()

# ========== 学生管理API ==========
@app.route('/api/admin/students', methods=['GET'])
def get_all_students():
    """
    获取学生列表（管理员接口）
    
    功能说明：
        获取所有学生信息，支持分页查询和模糊搜索。
    
    参数说明：
        page (int, 可选)：页码，默认值为1
        limit (int, 可选)：每页数量，默认值为20
        search (str, 可选)：搜索关键词，匹配姓名或学号
    
    返回数据：
        {
            "success": true,
            "students": [
                {
                    "student_id": 1,
                    "name": "张三",
                    "student_no": "G20240001",
                    "track": "理科",
                    "grade": "高三",
                    "status": "在读",
                    "enrollment_date": "2024-09-01",
                    "graduation_date": "2027-06-30"
                }
            ],
            "total": 1000
        }
    """
    conn = get_db_connection()
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        search = request.args.get('search', '')
        offset = (page - 1) * limit
        
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            if search:
                sql = """
                SELECT s.student_id, s.name, s.student_no, s.track, s.grade, s.status,
                       s.enrollment_date, s.graduation_date
                FROM students s
                WHERE s.name LIKE %s OR s.student_no LIKE %s
                ORDER BY s.student_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (f'%{search}%', f'%{search}%', limit, offset))
            else:
                sql = """
                SELECT s.student_id, s.name, s.student_no, s.track, s.grade, s.status,
                       s.enrollment_date, s.graduation_date
                FROM students s
                ORDER BY s.student_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (limit, offset))
            students = cursor.fetchall()
            
            # 获取总数
            if search:
                cursor.execute("SELECT COUNT(*) as total FROM students WHERE name LIKE %s OR student_no LIKE %s", (f'%{search}%', f'%{search}%'))
            else:
                cursor.execute("SELECT COUNT(*) as total FROM students")
            total = cursor.fetchone()['total']
            
            return jsonify({'success': True, 'students': students, 'total': total})
    finally:
        conn.close()

# 添加学生API
@app.route('/api/admin/students', methods=['POST'])
def add_student():
    """
    添加学生（管理员接口）
    
    功能说明：
        向系统中添加新的学生信息，包括姓名、学号和分科方向。
    
    业务逻辑：
        1. 验证学号是否已存在（学号唯一约束）
        2. 插入学生基本信息到students表
        3. 记录操作日志
    
    参数说明：
        name (str, 必填)：学生姓名
        student_no (str, 必填)：学号（唯一标识）
        track (str, 可选)：分科方向（理科/文科/空表示未分科）
    
    返回数据：
        {"success": true, "message": "学生添加成功"}
    
    数据库表：
        CREATE TABLE students (
            student_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            student_no VARCHAR(20) NOT NULL UNIQUE,
            track VARCHAR(10) DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    
    业务规则：
        - 学号必须唯一，避免重复录入
        - 分科方向在高一上学期为空，高一下学期开始选择
        - 支持批量导入时的单个添加操作
    
    设计考虑：
        学号采用学校统一编码规则（如G20240001表示2024级第1号学生），
        track字段用于区分文理分科，空值表示尚未分科。
    """
    data = request.get_json()
    name = data.get('name')
    student_no = data.get('student_no')
    track = data.get('track', '')
    
    # 参数验证
    if not name or not student_no:
        return jsonify({'success': False, 'message': '姓名和学号不能为空'}), 400
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学号是否已存在（唯一性约束检查）
            cursor.execute("SELECT * FROM students WHERE student_no = %s", (student_no,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '学号已存在，请使用其他学号'})
            
            # 添加学生记录
            sql = "INSERT INTO students (name, student_no, track) VALUES (%s, %s, %s)"
            cursor.execute(sql, (name, student_no, track))
            conn.commit()
            
            return jsonify({'success': True, 'message': '学生添加成功'})
    finally:
        conn.close()

# 修改学生API
@app.route('/api/admin/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.get_json()
    name = data.get('name')
    track = data.get('track')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学生是否存在
            cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '学生不存在'})
            
            # 更新学生信息
            update_fields = []
            update_values = []
            if name:
                update_fields.append("name = %s")
                update_values.append(name)
            if track is not None:
                update_fields.append("track = %s")
                update_values.append(track)
            
            if update_fields:
                update_values.append(student_id)
                sql = f"UPDATE students SET {', '.join(update_fields)} WHERE student_id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '学生信息更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除学生API
@app.route('/api/admin/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学生是否存在
            cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '学生不存在'})
            
            # 删除学生（级联删除相关记录）
            cursor.execute("DELETE FROM student_classes WHERE student_id = %s", (student_id,))
            cursor.execute("DELETE FROM scores WHERE student_id = %s", (student_id,))
            cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
            conn.commit()
            
            return jsonify({'success': True, 'message': '学生删除成功'})
    finally:
        conn.close()

# ========== 教师管理API ==========
# 获取所有教师API
@app.route('/api/admin/teachers', methods=['GET'])
def get_all_teachers():
    conn = get_db_connection()
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        search = request.args.get('search', '')
        offset = (page - 1) * limit
        
        with conn.cursor() as cursor:
            if search:
                sql = """
                SELECT teacher_id, name, employee_id as teacher_no, subjects as subject, is_head_teacher as is_headteacher
                FROM teachers
                WHERE name LIKE %s OR employee_id LIKE %s
                ORDER BY teacher_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (f'%{search}%', f'%{search}%', limit, offset))
            else:
                sql = """
                SELECT teacher_id, name, employee_id as teacher_no, subjects as subject, is_head_teacher as is_headteacher
                FROM teachers
                ORDER BY teacher_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (limit, offset))
            teachers = cursor.fetchall()
            
            # 获取总数
            if search:
                cursor.execute("SELECT COUNT(*) as total FROM teachers WHERE name LIKE %s OR employee_id LIKE %s", (f'%{search}%', f'%{search}%'))
            else:
                cursor.execute("SELECT COUNT(*) as total FROM teachers")
            total = cursor.fetchone()['total']
            
            return jsonify({'success': True, 'teachers': teachers, 'total': total})
    finally:
        conn.close()

@app.route('/api/admin/teacher-classes', methods=['GET'])
def get_all_teacher_classes():
    conn = get_db_connection()
    try:
        limit = int(request.args.get('limit', 500))
        
        with conn.cursor() as cursor:
            sql = """
            SELECT tc.*, t.name as teacher_name, t.subjects as teacher_subjects
            FROM teacher_classes tc
            LEFT JOIN teachers t ON tc.teacher_id = t.teacher_id
            LEFT JOIN classes c ON tc.class_id = c.class_id
            LIMIT %s
            """
            cursor.execute(sql, (limit,))
            records = cursor.fetchall()
            
            # 构建返回数据，包含班级名称
            result = []
            for record in records:
                class_id = record['class_id']
                # 根据班级ID确定年级：1-20=高一, 21-40=高二, 41-60=高三
                class_num = int(class_id)
                if class_num <= 20:
                    grade = '高一'
                elif class_num <= 40:
                    grade = '高二'
                else:
                    grade = '高三'
                class_name = f"{grade}{int(class_id):02d}"
                
                result.append({
                    'teacher_id': record['teacher_id'],
                    'teacher_name': record['teacher_name'],
                    'class_id': class_id,
                    'class_name': class_name,
                    'subject': record['subject'],
                    'is_homeroom': record.get('is_homeroom', 0)
                })
            
            return jsonify({'success': True, 'records': result, 'total': len(result)})
    finally:
        conn.close()

@app.route('/api/admin/teachers', methods=['POST'])
def add_teacher():
    data = request.get_json()
    name = data.get('name')
    teacher_no = data.get('teacher_no')
    subject = data.get('subject')
    is_headteacher = data.get('is_headteacher', 0)
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查工号是否已存在
            cursor.execute("SELECT * FROM teachers WHERE employee_id = %s", (teacher_no,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '工号已存在'})
            
            # 添加教师
            sql = "INSERT INTO teachers (name, employee_id, subjects, is_head_teacher) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (name, teacher_no, subject, is_headteacher))
            conn.commit()
            
            return jsonify({'success': True, 'message': '教师添加成功'})
    finally:
        conn.close()

# 修改教师API
@app.route('/api/admin/teachers/<int:teacher_id>', methods=['PUT'])
def update_teacher(teacher_id):
    data = request.get_json()
    name = data.get('name')
    subject = data.get('subject')
    is_headteacher = data.get('is_headteacher')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查教师是否存在
            cursor.execute("SELECT * FROM teachers WHERE teacher_id = %s", (teacher_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '教师不存在'})
            
            # 更新教师信息
            update_fields = []
            update_values = []
            if name:
                update_fields.append("name = %s")
                update_values.append(name)
            if subject:
                update_fields.append("subjects = %s")
                update_values.append(subject)
            if is_headteacher is not None:
                update_fields.append("is_head_teacher = %s")
                update_values.append(is_headteacher)
            
            if update_fields:
                update_values.append(teacher_id)
                sql = f"UPDATE teachers SET {', '.join(update_fields)} WHERE teacher_id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '教师信息更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除教师API
@app.route('/api/admin/teachers/<int:teacher_id>', methods=['DELETE'])
def delete_teacher(teacher_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查教师是否存在
            cursor.execute("SELECT * FROM teachers WHERE teacher_id = %s", (teacher_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '教师不存在'})
            
            # 删除教师
            cursor.execute("DELETE FROM teachers WHERE teacher_id = %s", (teacher_id,))
            conn.commit()
            
            return jsonify({'success': True, 'message': '教师删除成功'})
    finally:
        conn.close()

# ========== 班级管理API ==========
# 获取所有班级API
@app.route('/api/admin/classes', methods=['GET'])
def get_all_classes():
    conn = get_db_connection()
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        search = request.args.get('search', '')
        offset = (page - 1) * limit
        
        with conn.cursor() as cursor:
            if search:
                sql = """
                SELECT c.class_id, c.class_name, c.grade, t.name as headteacher_name
                FROM classes c
                LEFT JOIN teachers t ON c.head_teacher_id = t.teacher_id
                WHERE c.class_name LIKE %s
                ORDER BY c.class_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (f'%{search}%', limit, offset))
            else:
                sql = """
                SELECT c.class_id, c.class_name, c.grade, t.name as headteacher_name
                FROM classes c
                LEFT JOIN teachers t ON c.head_teacher_id = t.teacher_id
                ORDER BY c.class_id DESC
                LIMIT %s OFFSET %s
                """
                cursor.execute(sql, (limit, offset))
            classes = cursor.fetchall()
            
            # 获取总数
            if search:
                cursor.execute("SELECT COUNT(*) as total FROM classes WHERE class_name LIKE %s", (f'%{search}%',))
            else:
                cursor.execute("SELECT COUNT(*) as total FROM classes")
            total = cursor.fetchone()['total']
            
            return jsonify({'success': True, 'classes': classes, 'total': total})
    finally:
        conn.close()

# 添加班级API
@app.route('/api/admin/classes', methods=['POST'])
def add_class():
    data = request.get_json()
    class_name = data.get('class_name')
    grade = data.get('grade')
    headteacher_id = data.get('headteacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查班级名称是否已存在
            cursor.execute("SELECT * FROM classes WHERE class_name = %s", (class_name,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '班级名称已存在'})
            
            # 添加班级
            sql = "INSERT INTO classes (class_name, grade, head_teacher_id) VALUES (%s, %s, %s)"
            cursor.execute(sql, (class_name, grade, headteacher_id))
            conn.commit()
            
            return jsonify({'success': True, 'message': '班级添加成功'})
    finally:
        conn.close()

# 修改班级API
@app.route('/api/admin/classes/<int:class_id>', methods=['PUT'])
def update_class(class_id):
    data = request.get_json()
    class_name = data.get('class_name')
    headteacher_id = data.get('headteacher_id')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查班级是否存在
            cursor.execute("SELECT * FROM classes WHERE class_id = %s", (class_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '班级不存在'})
            
            # 更新班级信息
            update_fields = []
            update_values = []
            if class_name:
                update_fields.append("class_name = %s")
                update_values.append(class_name)
            if headteacher_id is not None:
                update_fields.append("head_teacher_id = %s")
                update_values.append(headteacher_id)
            
            if update_fields:
                update_values.append(class_id)
                sql = f"UPDATE classes SET {', '.join(update_fields)} WHERE class_id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '班级信息更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除班级API
@app.route('/api/admin/classes/<int:class_id>', methods=['DELETE'])
def delete_class(class_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查班级是否存在
            cursor.execute("SELECT * FROM classes WHERE class_id = %s", (class_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '班级不存在'})
            
            # 删除班级（级联删除相关记录）
            cursor.execute("DELETE FROM student_classes WHERE class_id = %s", (class_id,))
            cursor.execute("DELETE FROM classes WHERE class_id = %s", (class_id,))
            conn.commit()
            
            return jsonify({'success': True, 'message': '班级删除成功'})
    finally:
        conn.close()

# ========== 成绩管理API ==========
# 获取成绩列表API(管理员)
@app.route('/api/admin/scores', methods=['GET'])
def admin_get_all_scores():
    conn = get_db_connection()
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        student_id = request.args.get('student_id')
        semester = request.args.get('semester')
        subject = request.args.get('subject')
        offset = (page - 1) * limit
        
        with conn.cursor() as cursor:
            sql = """
            SELECT s.score_id, s.student_id, st.name as student_name, s.subject, 
                   s.score, s.full_score, s.semester, s.class_id, st.grade
            FROM scores s
            LEFT JOIN students st ON s.student_id = st.student_id
            WHERE 1=1
            """
            params = []
            
            if student_id:
                sql += " AND s.student_id = %s"
                params.append(student_id)
            if semester:
                sql += " AND s.semester = %s"
                params.append(semester)
            if subject:
                sql += " AND s.subject = %s"
                params.append(subject)
            
            sql += " ORDER BY s.score_id DESC LIMIT %s OFFSET %s"
            params.extend([limit, offset])
            
            cursor.execute(sql, params)
            scores = cursor.fetchall()
            
            # 将 score 字段转换为浮点数
            for score in scores:
                score['score'] = float(score['score'])
            
            # 获取总数
            count_sql = "SELECT COUNT(*) as total FROM scores WHERE 1=1"
            count_params = []
            if student_id:
                count_sql += " AND student_id = %s"
                count_params.append(student_id)
            if semester:
                count_sql += " AND semester = %s"
                count_params.append(semester)
            if subject:
                count_sql += " AND subject = %s"
                count_params.append(subject)
            
            cursor.execute(count_sql, count_params)
            total = cursor.fetchone()['total']
            
            return jsonify({'success': True, 'scores': scores, 'total': total})
    finally:
        conn.close()

# 添加成绩API(管理员)
@app.route('/api/admin/scores', methods=['POST'])
def admin_add_score():
    data = request.get_json()
    student_id = data.get('student_id')
    subject = data.get('subject')
    score = data.get('score')
    full_score = data.get('full_score', 100)
    semester = data.get('semester')
    class_id = data.get('class_id', 1)
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查学生是否存在
            cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '学生不存在'})
            
            # 添加成绩
            sql = "INSERT INTO scores (student_id, subject, score, full_score, semester, class_id) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (student_id, subject, score, full_score, semester, class_id))
            conn.commit()
            
            return jsonify({'success': True, 'message': '成绩添加成功'})
    finally:
        conn.close()

# 修改成绩API(管理员)
@app.route('/api/admin/scores/<int:score_id>', methods=['PUT'])
def admin_update_score(score_id):
    data = request.get_json()
    score = data.get('score')
    full_score = data.get('full_score')
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查成绩是否存在
            cursor.execute("SELECT * FROM scores WHERE score_id = %s", (score_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '成绩记录不存在'})
            
            # 更新成绩信息
            update_fields = []
            update_values = []
            if score is not None:
                update_fields.append("score = %s")
                update_values.append(score)
            if full_score is not None:
                update_fields.append("full_score = %s")
                update_values.append(full_score)
            
            if update_fields:
                update_values.append(score_id)
                sql = f"UPDATE scores SET {', '.join(update_fields)} WHERE score_id = %s"
                cursor.execute(sql, update_values)
                conn.commit()
                return jsonify({'success': True, 'message': '成绩更新成功'})
            else:
                return jsonify({'success': False, 'message': '没有需要更新的字段'})
    finally:
        conn.close()

# 删除成绩API(管理员)
@app.route('/api/admin/scores/<int:score_id>', methods=['DELETE'])
def admin_delete_score(score_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # 检查成绩是否存在
            cursor.execute("SELECT * FROM scores WHERE score_id = %s", (score_id,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': '成绩记录不存在'})
            
            # 删除成绩
            cursor.execute("DELETE FROM scores WHERE score_id = %s", (score_id,))
            conn.commit()
            
            return jsonify({'success': True, 'message': '成绩删除成功'})
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)