import pandas as pd
import matplotlib.pyplot as plt

# 进一步封装成画图函数
def draw_plot(data,title,xlabel,ylabel):
    # step 1:准备画布
    plt.figure(figsize=(8,6))

    # step 2:绘制图形
    x=data.index
    y=data["amount"]
    plt.plot(x,y,marker="o")
    # 显示数值标签
    for xi,yi in zip(x,y):
        plt.text(
            xi,
            yi+10,
            int(yi),
            ha="center",
            va="bottom"
        )
    plt.grid()

    # step 3:设置标题和坐标轴
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=30)
    plt.tight_layout()

    # step 4:保存并显示图片
    plt.savefig(f"{title}.png")
    plt.show()
