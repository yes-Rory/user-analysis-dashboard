import pandas as pd
import matplotlib.pyplot as plt

# step 1:read data
month_sales = pd.read_csv(
    "month_sales.csv",
    index_col=0
)
print(month_sales)

# step 2:准备画布
plt.figure(figsize=(8,6))

# step 3:绘制图形
x=month_sales.index
y=month_sales["amount"]
plt.plot(x,y,marker="o")
# 显示数值标签
for xi,yi in zip(x,y):
    plt.text(
        xi,
        yi+10,
        # f"{yi:0f}",
        int(yi),
        ha="center",
        va="bottom"
    )
plt.grid()

# step 4:设置标题和坐标轴
plt.title("Sales by Month")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.xticks(rotation=30)
plt.tight_layout()

# step 5:保存并显示图片
plt.savefig("month_sales.png")
plt.show()

# 第一步，读取文件
goods_sales = pd.read_csv("goods_sales.csv",index_col=0)

# 第二步：准备画布
plt.figure(figsize=(10,6))

# 第三步，绘制横向条纹图
x=goods_sales.index
y=goods_sales["amount"]
bars = plt.barh(x,y,height=0.6)
# 显示数值标签
for bar in bars:
    plt.text(
        bar.get_width(),
        bar.get_y()+bar.get_height()/2,
        int(bar.get_width()),
        va="center"
    )

# 第四步，设置标题和坐标轴
plt.title("Sales by Goods")
plt.ylabel("Goods")
plt.xlabel("Amount")
plt.yticks(rotation=30)
plt.tight_layout()

# 第五步：保存并显示图片
plt.savefig("goods_sales.png")
plt.show()

# 第一步，读取文件
city_sales = pd.read_csv("city_sales.csv",index_col=0)

# 第二步：准备画布
plt.figure(figsize=(10,6))

# 第三步，绘制横向条纹图
x=city_sales.index
y=city_sales["amount"]
bars = plt.barh(x,y,height=0.6)
# 显示数值标签
for bar in bars:
    plt.text(
        bar.get_width(),
        bar.get_y()+bar.get_height()/2,
        int(bar.get_width()),
        va="center"
    )

# 第四步，设置标题和坐标轴
plt.title("Sales by City")
plt.ylabel("City")
plt.xlabel("Amount")
plt.yticks(rotation=30)
plt.tight_layout()

# 第五步：保存并显示图片
plt.savefig("city_sales.png")
plt.show()