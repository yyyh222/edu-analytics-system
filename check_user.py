import pymysql

conn = pymysql.connect(host='localhost', user='root', password='123456', database='edu_analytics', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cursor = conn.cursor()

# 检查所有用户
cursor.execute("SELECT * FROM users LIMIT 10")
users = cursor.fetchall()
print("=== 用户列表 ===")
for user in users:
    print(f"ID: {user['id']}, 用户名: {user['username']}, 密码: {user['password']}, 角色: {user['role']}, 姓名: {user['name']}")

conn.close()