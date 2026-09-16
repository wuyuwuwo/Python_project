import matplotlib.pyplot as plt


"""使用 bar() 绘制四种算法的耗时：
methods = ["A", "B", "C", "D"]
times = [3, 5, 2, 7]
要求柱子为绿色、带黑色边框，并在顶部标注数值。"""
methods = ["A", "B", "C", "D"]
times = [3, 5, 2, 7]
plt.figure(figsize=(12, 5))
bars = plt.bar(
    methods, times,
    width=0.8,
    color="green",
    edgecolor="black",
)
plt.bar_label(bars, padding=0.1, color="black")
plt.show()