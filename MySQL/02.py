import pymysql

conn = pymysql.connect(
    host = '127.0.0.1',
    port = 3306,
    user = 'root',
    password = '477611251',
    database = 'school_db',
    charset = 'utf8mb4',
    autocommit = False
)

# 练习1：新增学生
#编写 Python 函数，向 students 表添加学生“王强”，年龄20岁，性别男，成绩89分。
sql_1 = """
INSERT IGNORE INTO students(id, name, age, gender, score)
VALUES(%s, %s, %s, %s, %s)
"""
data = (6,'王强',20,'男',89)
with conn.cursor() as cursor:
    cursor.execute(sql_1, data)
conn.commit()

# 练习2：条件查询
# 查询成绩大于等于90分的所有学生，并按成绩从高到低排序。
sql_2 = """
SELECT *
FROM students
WHERE score >= 90
ORDER BY score DESC
"""
with conn.cursor() as cursor:
    cursor.execute(sql_2)
    print(cursor.fetchall())
conn.commit()
# 练习3：修改学生
# 将 ID 为1的学生成绩修改为96分。
sql_3 = """
UPDATE students
SET score = 90
WHERE id = 1
"""
with conn.cursor() as cursor:
    cursor.execute(sql_3)
conn.commit()

# 练习4：删除学生
# 编写函数，根据学生 ID 删除学生，并输出实际删除行数。
sql_4 = """
DELETE FROM students
WHERE id = %s
"""
params = input('请输入删除学生ID:')
with conn.cursor() as cursor:
    cursor.execute(sql_4, (params,))
    print(cursor.rowcount)
conn.commit()
# 练习5：事务回滚
# 先修改学生成绩，再人为抛出异常，验证 rollback() 能否撤销尚未提交的修改。
sql_5 = """
DELETE FROM students
WHERE id = %s
"""
params = input('请输入删除学生ID:')
try:
    with conn.cursor() as cursor:
        cursor.execute(sql_5, (params,))
    conn.commit()

except pymysql.err.OperationalError:
    conn.rollback()
    print('撤销')
conn.close()