import pymysql

# 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',  # 替换为你的MySQL密码
    'database': 'edu_analytics'
}

def init_database():
    # 先连接到MySQL服务器
    conn = pymysql.connect(
        host=db_config['host'],
        user=db_config['user'],
        password=db_config['password'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    try:
        with conn.cursor() as cursor:
            # 创建数据库
            cursor.execute("CREATE DATABASE IF NOT EXISTS edu_analytics DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print("数据库创建成功")
            
            # 切换到创建的数据库
            cursor.execute("USE edu_analytics")
            
            # 创建用户表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(50) NOT NULL,
                role ENUM('student', 'teacher', 'admin') NOT NULL,
                name VARCHAR(50) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
            print("用户表创建成功")
            
            # 创建课程表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id INT AUTO_INCREMENT PRIMARY KEY,
                course_code VARCHAR(50) NOT NULL UNIQUE,
                course_name VARCHAR(100) NOT NULL,
                credits INT NOT NULL,
                teacher_id INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)
            print("课程表创建成功")
            
            # 创建成绩表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS scores (
                id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT NOT NULL,
                subject VARCHAR(50) NOT NULL,
                score FLOAT NOT NULL,
                full_score FLOAT DEFAULT 100,
                semester VARCHAR(20) NOT NULL,
                class_id INT DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)
            print("成绩表创建成功")
            
            # 创建通知表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS notifications (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                title VARCHAR(100) NOT NULL,
                content TEXT NOT NULL,
                is_read BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)
            print("通知表创建成功")
            
            # 创建作业表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                teacher_id INT NOT NULL,
                subject VARCHAR(50) NOT NULL,
                title VARCHAR(100) NOT NULL,
                content TEXT NOT NULL,
                deadline DATE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)
            print("作业表创建成功")
            
            # 创建作业提交表
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS submissions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                assignment_id INT NOT NULL,
                student_id INT NOT NULL,
                content TEXT,
                file_path VARCHAR(255),
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status ENUM('submitted', 'graded') DEFAULT 'submitted',
                score FLOAT,
                comment TEXT,
                graded_at TIMESTAMP NULL,
                FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
                FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
                UNIQUE KEY unique_submission (assignment_id, student_id)
            )
            """)
            print("作业提交表创建成功")
            
            # 插入测试数据
            # 插入管理员用户
            cursor.execute("INSERT IGNORE INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", 
                         ('admin', 'admin123', 'admin', '管理员'))
            
            # 插入教师用户
            teachers = [
                ('teacher1', 'teacher123', 'teacher', '张老师'),
                ('teacher2', 'teacher123', 'teacher', '李老师'),
                ('teacher3', 'teacher123', 'teacher', '王老师'),
                ('teacher4', 'teacher123', 'teacher', '刘老师'),
                ('teacher5', 'teacher123', 'teacher', '陈老师')
            ]
            for teacher in teachers:
                cursor.execute("INSERT IGNORE INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", teacher)
            
            # 插入学生用户
            for i in range(1, 301):
                cursor.execute("INSERT IGNORE INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", 
                             (f'student{i}', 'student123', 'student', f'学生{i}'))
            
            # 插入课程数据
            course_categories = [
                ('MATH', '数学类', 4),
                ('ENG', '英语类', 4),
                ('PHY', '物理类', 3),
                ('CS', '计算机类', 4),
                ('CHEM', '化学类', 3),
                ('BIO', '生物类', 3),
                ('HIST', '历史类', 2),
                ('GEO', '地理类', 2),
                ('POL', '政治类', 2),
                ('ART', '艺术类', 2)
            ]
            
            courses = []
            course_id = 1
            for prefix, category, credits in course_categories:
                for i in range(1, 4):  # 每个类别3门课程
                    course_code = f'{prefix}{i:03d}'
                    course_name = f'{category}课程{i}'
                    teacher_id = (course_id % 5) + 2  # 分配给不同的教师
                    courses.append((course_code, course_name, credits, teacher_id))
                    course_id += 1
            
            for course in courses:
                cursor.execute("INSERT IGNORE INTO courses (course_code, course_name, credits, teacher_id) VALUES (%s, %s, %s, %s)", course)
            
            # 插入成绩数据
            import random
            semesters = ['2023-2024-1', '2023-2024-2', '2024-2025-1', '2024-2025-2']
            subjects = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治', '信息技术']
            
            for student_id in range(6, 306):  # 学生ID从6到305
                # 为每个学生随机选择8个科目
                selected_subjects = random.sample(subjects, 8)
                for subject in selected_subjects:
                    for semester in semesters:
                        score = random.randint(60, 100)
                        cursor.execute("INSERT IGNORE INTO scores (student_id, subject, score, full_score, semester, class_id) VALUES (%s, %s, %s, %s, %s, %s)", 
                                     (student_id, subject, score, 100, semester, random.randint(1, 5)))
            
            # 插入通知数据
            notification_templates = [
                ('系统通知', '欢迎使用教育数据分析系统'),
                ('课程通知', '课程时间调整通知'),
                ('成绩通知', '期中考试成绩已发布'),
                ('活动通知', '校园活动报名开始'),
                ('提醒通知', '缴费截止日期提醒'),
                ('考试通知', '期末考试安排'),
                ('讲座通知', '学术讲座邀请'),
                ('评选通知', '优秀学生评选开始'),
                ('奖学金通知', '奖学金申请开始'),
                ('就业通知', '校园招聘信息')
            ]
            
            # 为每个用户生成15条通知
            for user_id in range(1, 306):  # 所有用户
                for i in range(15):
                    template = random.choice(notification_templates)
                    title = template[0]
                    content = f'{template[1]} - {i+1}'
                    is_read = random.choice([True, False])
                    cursor.execute("INSERT IGNORE INTO notifications (user_id, title, content, is_read) VALUES (%s, %s, %s, %s)", 
                                 (user_id, title, content, is_read))
            
            conn.commit()
            print("测试数据插入成功")
    except Exception as e:
        print(f"数据库初始化失败: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    init_database()
