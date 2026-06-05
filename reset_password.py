import pymysql
import bcrypt

conn = pymysql.connect(host='localhost', user='root', password='123456', database='edu_analytics', charset='utf8mb4')
cursor = conn.cursor()

# 重置admin密码为 admin123
new_password = 'admin123'
hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("UPDATE users SET password = %s WHERE username = 'admin'", (hashed_password,))
conn.commit()

# 重置teacher1密码为 teacher123
hashed_password = bcrypt.hashpw('teacher123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("UPDATE users SET password = %s WHERE username = 'teacher1'", (hashed_password,))
conn.commit()

# 重置student1密码为 student123
hashed_password = bcrypt.hashpw('student123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("UPDATE users SET password = %s WHERE username = 'student1'", (hashed_password,))
conn.commit()

print("密码重置成功！")
conn.close()