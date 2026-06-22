# 电商销售分析（Dashboard）

## 项目背景

在电商平台中，订单总数、商品总销售额、平均每笔订单成交金额、
平均每个用户销售金额等指标在一定程度上能够衡量店铺销售情况。
通过分析商品、地区、用户及时间维度的销售表现，
识别销售增长机会，为商品运营、区域运营和营销活动提供数据支持。

## 数据说明

模拟电商订单数据，字段包含如下：
- order_id:订单号
- customer_id：用户唯一标识
- order_date：下单日期
- product：商品
- amount：销售额
- city：城市

## 可视化结果

![month sales](month_sales.png)
![goods sales](goods_sales.png)
![city sales](city_sales.png)

## 核心发现

- ShenZhen地区销售额最高，贡献了主要销售收入，
说明该地区用户消费能力较强，可作为重点运营区域。

- Laptop为销售额最高商品，是平台核心收入来源；
Watch销售额最低，可考虑通过套餐销售或优惠活动提升销量。

- 月度销售额存在明显波动，
2月达到销售峰值，5月销售额最低。
未来可针对淡季开展促销活动，提高销售转化率。

## 核心指标
- GMV（Gross Merchandise Volume）：商品成交总金额
- AOV（Average Order Value）：平均订单金额
- ARPU（Average Revenue Per User）：平均用户成交金额
- Repurchase Rate：复购率

## 分析流程
- 构造并清洗订单数据；

- 计算 GMV、AOV、ARPU、复购率等核心指标；

- 从商品、城市、用户和时间维度分析销售表现；

- 输出统计结果并保存为csv;

- 使用 Matplotlib 绘制销售趋势图和销售排行图。

## 技术栈
- Python
- Pandas
- Matplotlib
- Git
- GitHub