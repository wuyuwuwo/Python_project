#算术运算符:+ - * / // % **
print("10 + 4 =",10 + 4)
print("10 - 4 =",10 - 4)
print("10 * 4 =",10 * 4)
print("10 / 4 =",10 / 4)
print("10 // 4 =",10 // 4)
print("10 % 4 =",10 % 4)
print("10 ** 4 =",10 ** 4)

#计算
x = float(input("请输入x的值:"))
y = float(input("请输入y的值:"))

print("x + y =",x + y)
print("x - y =",x - y)

#赋值运算符+= -= *= /= //= %= **=
num = 85

num += 10
print(num)

num -= 10
print(num)

num *= 10
print(num)

num /= 10
print(num)

num //= 10
print(num)

num %= 3
print(num)

num **= 3
print(num)

#比较运算符== != <= >= < >
print("100 == 100:",100 == 100)
print("100 != 100:",100 != 100)
print("100 < 100:",100 < 100)
print("100 > 100:",100 > 100)
print("100 >= 100:",100 >= 100)
print("100 <= 100:",100 <= 100)

#逻辑运算符and or not
n = int(input("请输入一个整数:"))
print(f"{n}在10-20之间:",n <=20 and n>=10)
print(f"{n}在10-20之间:",10 <= n <= 20)
print(f"{n}不在10-20之间:",n >20 or n < 10)