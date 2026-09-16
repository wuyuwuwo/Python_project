#常见数据类型
#type()获取数据类型
print("Hello")
print(type("Hello"))
print(type(10))
print(type(3.14))
print(type(True))
print(type(False))
print(type(None))

num = 100
print(type(num))

#isinstance判断数据类型是否是指定类型
print(isinstance(num,int))
print(isinstance(num,float))
print(isinstance(num,bool))


#字符串
s1 = "Hello"
s2 = 'Python'
s3 = """"
Hello:
    欢迎Python
    一键三连
"""

print(s1)
print(s2)
print(s3)

print(type(s1))
print(type(s2))
print(type(s3))

#转义字符\' \" \n \t
a1 = 'It\'s very good'
print(a1)

a2 = "It's very good"
print(a2)

print("\nHello:\n\t欢迎Python\n\t一键三连")

#字符串拼接
s1 = "Hello" " Python""!"
print(s1)

a1 ="Hello"
a2 =" Python"
print(a1 + a2 + "!")

name = "刘晟赫"
age = 18
print("大家好,我叫%s,今年%s岁了" % (name,age))
print(f"大家好,我叫{name},今年{age}岁了")

