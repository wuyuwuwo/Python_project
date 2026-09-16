import pymysql
from pymysql.cursors import DictCursor

conn = pymysql.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    password = "477611251",
    database = "school_db",
    charset = "utf8mb4",
)# type: ignore

# 练习1：使用 PyMySQL 连接 school_db 数据库，打印“连接成功”，最后关闭连接。
conn.ping(reconnect=False)
print('连接成功')


# 练习2：使用 fetchone() 查询 id=2 的学生，要求使用参数化 SQL。
cursor = conn.cursor()
sql_1 = "select * from students where id=%s"
cursor.execute(sql_1,(2,))
print(cursor.fetchall())


# 练习3：使用 fetchall() 查询全部学生姓名，按 id 升序排列。
sql_2 = "select id, name from students order by id"
cursor.execute(sql_2)
print(cursor.fetchall())


# 练习4：使用 DictCursor 查询成绩大于80分的学生，按成绩降序排列。
cursor_ = conn.cursor(DictCursor)
sql_3 = "select * from students where score > 80 order by score desc"
cursor_.execute(sql_3)
print(cursor_.fetchall())
cursor_.close()

# 练习5：先使用 fetchone() 获取第一行，再使用 fetchmany(2) 获取接下来的两行，观察读取位置
sql_4 = "select * from students"
cursor.execute(sql_4)
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(cursor.fetchall())
cursor.close()
conn.close()