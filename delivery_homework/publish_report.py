# Databricks notebook source
# MAGIC %run ./_config

# COMMAND ----------

dbutils.widgets.text("run_date", "2026-12-01")
run_date = dbutils.widgets.get("run_date")

# COMMAND ----------

# Read the daily gold results
report = (
    spark.read.table("daily_cuisine_revenue")
    .filter(f"run_date = '{run_date}'")
)

display(report)

# COMMAND ----------

# Publish the daily report
(
    report.write
    .format("delta")
    .mode("overwrite")
    .option("replaceWhere", f"run_date = '{run_date}'")
    .saveAsTable("daily_report")
)

print(f"Report published for {run_date}")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM daily_report
# MAGIC ORDER BY run_date, cuisine;