# Databricks notebook source
# MAGIC %run ./_config

# COMMAND ----------

dbutils.widgets.text("run_date", "2026-12-01")
run_date = dbutils.widgets.get("run_date")

print(run_date)

# COMMAND ----------

deliveries = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(f"{DELIVERIES_DIR}/deliveries_{run_date}.csv")
)

display(deliveries.limit(10))
deliveries.printSchema()

# COMMAND ----------

restaurants = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(RESTAURANTS_PATH)
)

display(restaurants.limit(10))
restaurants.printSchema()

# COMMAND ----------

from pyspark.sql import functions as F

deliveries = deliveries.withColumn("run_date", F.lit(run_date))

display(deliveries.limit(5))

# COMMAND ----------

if spark.catalog.tableExists("deliveries_bronze"):
    deliveries.write.mode("overwrite") \
        .option("replaceWhere", f"run_date = '{run_date}'") \
        .saveAsTable("deliveries_bronze")
else:
    deliveries.write.mode("overwrite").saveAsTable("deliveries_bronze")

# COMMAND ----------

restaurants.write.mode("overwrite").saveAsTable("restaurants")

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT run_date, COUNT(*) AS total_rows
# MAGIC FROM deliveries_bronze
# MAGIC GROUP BY run_date
# MAGIC ORDER BY run_date;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_restaurants
# MAGIC FROM restaurants;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT run_date, COUNT(*) AS total_rows
# MAGIC FROM workspace.delivery_homework.deliveries_bronze
# MAGIC GROUP BY run_date
# MAGIC ORDER BY run_date;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.delivery_homework.daily_report
# MAGIC ORDER BY run_date, cuisine;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT run_date,
# MAGIC        COUNT(*) AS cuisine_count,
# MAGIC        SUM(total_orders) AS total_orders
# MAGIC FROM workspace.delivery_homework.daily_report
# MAGIC GROUP BY run_date
# MAGIC ORDER BY run_date;