#while循环
i = 1
while i < 10:
    print("Hello World!")
    i += 1
else:
    print("结束")


#while求1-100的偶数和
total = 0
i = 1

while i <= 101:
    if i % 2 == 0 :
        total += i
    i += 1
print(f"和为{total}")


#continue与break
while True:
    account = input("请输入账号:")
    password = input("请输入密码:")

    if account == "" or password == "":
        print("账号和密码不能为空,请重新输入")
        continue

    if account == "477611251" and password == "12345678":
        print("密码正确,登录成功")
        break
    elif account == "2588" and password == "8888":
        print()
        break
    else:
        print("账号或密码错误,请重新输入")



#数字炸弹
import random
random_num = random.randint(1,100)

while True:
    num = int(input("请输入数字:"))

    if num > random_num:
        print("数字太大了")
    elif num < random_num:
        print("数字太小了")
    else:
        print(f"正确,数字为{random_num}")
        break