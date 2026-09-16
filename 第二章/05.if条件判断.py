#if
score = float(input("你成绩多少:"))

if score >= 60:
    print("恭喜你及格了")
print("-------------")


#if ...else的应运
account_1 = "477611251"
password_1 = "477611251"

account = input("请输入账号:")
password = input("请输入密码:")

if account == account_1 and password == password_1:
    print("登陆成功")
else:
    print("登录失败")


#if...elif...else
account = input("请输入账号:")
password = input("请输入密码:")

if account == "477611251" and password == "477611251":
    print("登录成功")
elif account == "12345678" and password == "88888888":
    print("登录成功")
elif account == "11111111" and password == "22223333":
    print("登录成功")
else :
    print("登录失败")


#判断三角形
a = float(input("请输入三角形的第一条边:"))
b = float(input("请输入三角形的第二条边:"))
c = float(input("请输入三角形的第三条边:"))

if a + b > c and a + c > b and b + c > a :
    if a == b and b == c :
        print("三角形是等腰三角形")
    elif a == b or b == c or c == a :
        print("三角形是等边三角形")
    elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2 :
        print("三角形是直角三角形")
    else :
        print("三角形是普通三角形")
else :
    print("三角形不成立")























