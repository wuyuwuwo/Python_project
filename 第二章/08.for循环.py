#for循环
msg = input("输入字符串:")

for s in msg:
    print(s)
else:
    print("结束")

#range,求1-100的奇数和
total = 0

for num in range(1,101,1):
    if num % 2 != 0:
        total += num
    num += 1
print(f"和无{total}")


#乘法表
for num_1 in range(1,10):
    for num_2 in range(1,num_1 + 1):
        print(f"{num_2} × {num_1} = {num_1 * num_2}", end="\t")
    print()