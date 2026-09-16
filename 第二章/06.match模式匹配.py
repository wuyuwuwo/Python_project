#简单计算器
num_1 = float(input("请输入第一个数字:"))
num_2 = float(input("请输入第二个数字:"))
oper = input("请输入运算符号:")

match oper:
    case "+":
        print(f"{num_1} + {num_2} = {num_1 + num_2}")
    case "-":
        print(f"{num_1} - {num_2} = {num_1 - num_2}")
    case "*":
        print(f"{num_1} * {num_2} = {num_1 * num_2}")
    case "/":
        print(f"{num_1} / {num_2} = {num_1 / num_2}")
    case _:
        print("不支持")