import pandas as pd

# step 1:构造订单数据
order = pd.DataFrame({
    "order_id":[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120],
    "customer_id":[1,1,2,2,2,3,3,3,4,5,6,6,6,6,7,8,8,9,10,10],
    "order_date":["2026-06-18","2026-02-18","2026-01-06","2026-06-06","2026-06-18",
                  "2026-01-11","2026-02-01","2026-01-10","2026-01-25","2026-05-10",
                  "2026-03-08","2026-03-18","2026-04-06","2026-06-06","2026-02-18",
                  "2026-05-10","2026-02-03","2026-03-03","2026-04-15","2026-06-01"],
    "product":["Phone","Ipad","Laptop","Watch","Phone","Ipad","Laptop",
               "Watch","Phone","Ipad","Laptop","Watch","Phone","Ipad",
               "Laptop","Watch","Phone","Ipad","Laptop","Watch"],
    "amount":[2000,3000,5000,1000,3000,1000,4000,500,6000,2000,
              8000,600,4000,1000,9000,800,5000,5000,9000,1500],
    "city":["GuangZhou","ShenZhen","GuangZhou","GuangZhou","Taipei",
            "ShenZhen","ShenZhen","GuangZhou","ShenZhen","Taipei",
            "ShenZhen","GuangZhou","Taipei","ShenZhen","ShenZhen",
            "ShenZhen","GuangZhou","Taipei","Taipei","ShenZhen"]
})
print(order)

# step 2:数据处理，将字符串转化成日期类型
order["order_date"]=pd.to_datetime(order["order_date"])

# step 3:数据分析
# 商品成交总额Gross Merchandise Volume
gmv = order["amount"].sum()
total_sales=order["order_id"].count()
total_users = order["customer_id"].nunique()
# 平均每单成交价格 Average Order Value
aov=(gmv / total_sales).round(2)
# 计算用户平均销售额 ARPU(Average Revenue Per User)
avg_user_sales=( gmv/ total_users).round(2)
# print(avg_user_sales)
# print(gmv)
# print(total_sales)
# print(total_users)
# print(aov)

# 统计月销售趋势 需要同时保留年+月份组合
month = order["order_date"].dt.strftime("%Y-%m")
month_sales = order.groupby(month)["amount"].sum()
print(month_sales)
# 保存至csv
month_sales.to_csv("month_sales.csv")

# 计算Top商品：即商品累计销售额
goods_sales = (
    order.groupby("product")["amount"]
    .sum()
    .sort_values(ascending=False))
print(goods_sales)
goods_sales.to_csv("goods_sales.csv")

# 计算Top城市
city_sales = (
    order.groupby("city")["amount"]
    .sum()
    .sort_values(ascending=False)
)
print(city_sales)
city_sales.to_csv("city_sales.csv")

# 计算用户消费排行,用户累计消费金额
customer_sales = (
    order.groupby("customer_id")["amount"]
    .sum()
    .sort_values(ascending=False)
)
print(customer_sales)
# reset_index()可以转换成dataframe

# 计算复购率 
user_orders = (
    order.groupby("customer_id")["order_id"]
    .count())
# 复购用户：下单次数 >= 2的用户
repurchase_count=user_orders[user_orders >=2].count()
repurchase_rate = (
    repurchase_count / total_users *100
).round(2)
print(repurchase_rate)