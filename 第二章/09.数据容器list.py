#列表定义
s = ["A", "B", "C", "D", "E", "F", "G", "H"]

print(type(s))

print(s[0])
print(s[-8])
print(type(s[0]))

print(s[1:5:2])
print(type(s[1:5:2]))
print(s[-8:])
print(s[:8])



#append在列表的尾部追加元素
s.append("I")
print(s)

#insert在指定索引之前，插入该元素
s.insert(4,"D")
print(s)

#remove移除列表中第一个匹配到的值
s.remove("F")
print(s)

#pop删除列表中指定索引位置的元素(如果未指定索引，默认删最后一个）
s.pop(1)
print(s)
s.pop()
print(s)

#reverse反转列表元素
s.reverse()
print(s)

#sort对列表进行排序(列表元素的数据类型一致，才可以进行排序)
s.sort()
print(s)



#min,max,sum.len
num_list = []

for i in range(5):
    num = float(input("请输入数字:"))
    num_list.append(num)
print(num_list)

num_list.sort()
print("排列后:",num_list)

print("最小值:",min(num_list))
print("最大值:",max(num_list))
print("和:",sum(num_list))
print("平均值",sum(num_list)/len(num_list))



#合并列表
a = [13,43,76,54,36,75]
b = [22,42,54,12,76]

#循环
for temp in b:
    a.append(temp)
print(a)

#使用+运算符直接合并
c = a + b
print(c)

#使用*进行解包操作
c = [*a,*b]
print(c)

#判断一个元素是否存在于列表之中
c = []
for temp in a:
    if temp not in c:
        c.append(temp)
print(c)



#列表推导式,1-20的平方
num_list1 = []

for num in range(1,21):
    num_list1.append(num**2)
print(num_list1)

num_list2 = [num**2 for num in range(1,21)]
print(num_list2)

#其中3的倍数
num_list3 = [num**3 for num in range(1,21) if num % 3 == 0]
print(num_list3)