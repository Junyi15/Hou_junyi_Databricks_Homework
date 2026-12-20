from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(name="deliveries_silver")
@dp.expect_or_drop("valid_order_amount", "order_amount > 0")
@dp.expect_or_drop("valid_courier", "courier_id IS NOT NULL")
@dp.expect("valid_delivery_time", "delivered_ts >= order_ts")
def deliveries_silver():
    return spark.read.table("workspace.delivery_homework.deliveries_bronze")
