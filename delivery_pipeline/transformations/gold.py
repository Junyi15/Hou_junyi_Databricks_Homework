from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.materialized_view(name="daily_cuisine_revenue")
def daily_cuisine_revenue():
    deliveries = spark.read.table("deliveries_silver")
    restaurants = spark.read.table(
        "workspace.delivery_homework.restaurants"
    )
    return (
        deliveries
        .join(restaurants, "restaurant_id", "inner")
        .groupBy("run_date", "cuisine")
        .agg(
            F.count("*").alias("total_orders"),
            F.round(F.sum("order_amount"), 2).alias("total_revenue")
        )
    )
