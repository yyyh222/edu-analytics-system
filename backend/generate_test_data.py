import pymysql
import random
import time
from datetime import datetime, timedelta

# 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'database': 'edu_analytics',
    'charset': 'utf8mb4'
}

# 连接数据库
conn = pymysql.connect(**db_config)
cursor = conn.cursor()

# 生成随机字符串
def random_string(length=8):
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return ''.join(random.choice(letters) for _ in range(length))

# 生成随机数字
def random_number(min_val, max_val):
    return random.randint(min_val, max_val)

# 生成随机日期
def random_date(start_date, end_date):
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return start_date + timedelta(days=random_days)

# 生成测试用户
def generate_users():
    # 生成管理员
    admin_data = [
        ('admin', 'admin123', 'admin', '管理员'),
        ('admin2', 'admin123', 'admin', '管理员2')
    ]
    
    # 生成教师
    teacher_data = []
    for i in range(1, 11):
        username = f'teacher{i}'
        password = 'teacher123'
        role = 'teacher'
        name = f'教师{i}'
        teacher_data.append((username, password, role, name))
    
    # 生成学生
    student_data = []
    for i in range(1, 301):
        username = f'student{i}'
        password = 'student123'
        role = 'student'
        name = f'学生{i}'
        student_data.append((username, password, role, name))
    
    # 插入数据
    try:
        # 清空用户表
        cursor.execute("TRUNCATE TABLE users")
        
        # 插入管理员
        cursor.executemany("INSERT INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", admin_data)
        
        # 插入教师
        cursor.executemany("INSERT INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", teacher_data)
        
        # 插入学生
        cursor.executemany("INSERT INTO users (username, password, role, name) VALUES (%s, %s, %s, %s)", student_data)
        
        conn.commit()
        print("用户数据生成成功")
    except Exception as e:
        print(f"生成用户数据时出错: {e}")
        conn.rollback()

# 生成测试课程
def generate_courses():
    # 课程数据
    courses = [
        ('MATH101', '高等数学', 4, 1),
        ('ENG101', '大学英语', 4, 2),
        ('PHY101', '大学物理', 3, 3),
        ('CHEM101', '大学化学', 3, 4),
        ('CS101', '计算机基础', 3, 5),
        ('ECON101', '经济学原理', 2, 6),
        ('HIST101', '中国历史', 2, 7),
        ('POL101', '政治学原理', 2, 8),
        ('BIO101', '生物学基础', 3, 9),
        ('ART101', '艺术欣赏', 2, 10)
    ]
    
    try:
        # 清空课程表
        cursor.execute("TRUNCATE TABLE courses")
        
        # 插入课程
        cursor.executemany("INSERT INTO courses (course_code, course_name, credits, teacher_id) VALUES (%s, %s, %s, %s)", courses)
        
        conn.commit()
        print("课程数据生成成功")
    except Exception as e:
        print(f"生成课程数据时出错: {e}")
        conn.rollback()

# 生成测试成绩
def generate_scores():
    # 生成成绩数据
    score_data = []
    semesters = ['2025-2026-1', '2025-2026-2']
    
    for student_id in range(6, 306):  # 学生ID从6开始
        for course_id in range(1, 11):  # 10门课程
            for semester in semesters:
                score = round(random.uniform(60, 100), 2)
                score_data.append((student_id, course_id, score, semester))
    
    try:
        # 清空成绩表
        cursor.execute("TRUNCATE TABLE scores")
        
        # 批量插入成绩
        batch_size = 1000
        for i in range(0, len(score_data), batch_size):
            batch = score_data[i:i+batch_size]
            cursor.executemany("INSERT INTO scores (student_id, course_id, score, semester) VALUES (%s, %s, %s, %s)", batch)
        
        conn.commit()
        print("成绩数据生成成功")
    except Exception as e:
        print(f"生成成绩数据时出错: {e}")
        conn.rollback()

# 生成测试活动日志
def generate_activity_logs():
    # 活动类型
    actions = ['登录系统', '退出系统', '查看成绩', '修改信息', '添加课程', '删除课程', '录入成绩', '导出数据']
    
    # 生成活动日志数据
    activity_data = []
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 4, 10)
    
    for user_id in range(1, 306):  # 所有用户
        # 每个用户生成10-20条活动记录
        for _ in range(random_number(10, 20)):
            username = f'user{user_id}'
            if user_id <= 2:
                role = 'admin'
                username = f'admin{user_id}'
            elif user_id <= 11:
                role = 'teacher'
                username = f'teacher{user_id-2}'
            else:
                role = 'student'
                username = f'student{user_id-11}'
            
            action = random.choice(actions)
            description = f'{username} {action}'
            created_at = random_date(start_date, end_date)
            
            activity_data.append((user_id, username, role, action, description, created_at))
    
    try:
        # 清空活动日志表
        cursor.execute("TRUNCATE TABLE activity_logs")
        
        # 批量插入活动日志
        batch_size = 1000
        for i in range(0, len(activity_data), batch_size):
            batch = activity_data[i:i+batch_size]
            cursor.executemany("INSERT INTO activity_logs (user_id, username, role, action, description, created_at) VALUES (%s, %s, %s, %s, %s, %s)", batch)
        
        conn.commit()
        print("活动日志数据生成成功")
    except Exception as e:
        print(f"生成活动日志数据时出错: {e}")
        conn.rollback()

# 生成测试通知
def generate_notifications():
    # 通知内容
    notifications = [
        ('系统更新通知', '系统将于本周末进行维护更新，届时可能会短暂影响服务'),
        ('成绩发布通知', '本学期期末考试成绩已发布，请及时查看'),
        ('课程注册通知', '下学期课程注册即将开始，请提前做好准备'),
        ('学术讲座通知', '本周将举办关于人工智能的学术讲座，欢迎参加'),
        ('奖学金通知', '2026年度奖学金评选结果已公布，请查看详情')
    ]
    
    # 生成通知数据
    notification_data = []
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 4, 10)
    
    for user_id in range(1, 306):  # 所有用户
        # 每个用户生成3-5条通知
        for _ in range(random_number(3, 5)):
            title, content = random.choice(notifications)
            created_at = random_date(start_date, end_date)
            notification_data.append((user_id, title, content, 0, created_at))
    
    try:
        # 清空通知表
        cursor.execute("TRUNCATE TABLE notifications")
        
        # 批量插入通知
        batch_size = 1000
        for i in range(0, len(notification_data), batch_size):
            batch = notification_data[i:i+batch_size]
            cursor.executemany("INSERT INTO notifications (user_id, title, content, is_read, created_at) VALUES (%s, %s, %s, %s, %s)", batch)
        
        conn.commit()
        print("通知数据生成成功")
    except Exception as e:
        print(f"生成通知数据时出错: {e}")
        conn.rollback()

# 主函数
def main():
    print("开始生成测试数据...")
    
    # 禁用外键约束
    try:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        conn.commit()
        print("外键约束已禁用")
    except Exception as e:
        print(f"禁用外键约束时出错: {e}")
    
    # 生成用户数据
    generate_users()
    time.sleep(1)
    
    # 生成课程数据
    generate_courses()
    time.sleep(1)
    
    # 生成成绩数据
    generate_scores()
    time.sleep(1)
    
    # 生成活动日志数据
    generate_activity_logs()
    time.sleep(1)
    
    # 生成通知数据
    generate_notifications()
    
    # 启用外键约束
    try:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conn.commit()
        print("外键约束已启用")
    except Exception as e:
        print(f"启用外键约束时出错: {e}")
    
    print("测试数据生成完成！")

if __name__ == "__main__":
    main()
    
    # 关闭连接
    cursor.close()
    conn.close()