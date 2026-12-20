# Databricks notebook source
# MAGIC %run ./_config

# COMMAND ----------

dbutils.widgets.text("run_date", "2026-12-01")
run_date = dbutils.widgets.get("run_date")

# COMMAND ----------

#count bronze and silver
bronze_count = (
    spark.read.table("deliveries_bronze")
    .filter(f"run_date = '{run_date}'")
    .count()
)

silver_count = (
    spark.read.table("deliveries_silver")
    .filter(f"run_date = '{run_date}'")
    .count()
)

print(f"Bronze rows: {bronze_count}")
print(f"Silver rows: {silver_count}")

# COMMAND ----------

#count drop rate and pass/fail
dropped_count = bronze_count - silver_count

if bronze_count > 0:
    drop_rate = dropped_count / bronze_count
else:
    drop_rate = 1.0

if drop_rate < 0.05:
    quality_status = "PASS"
else:
    quality_status = "FAIL"

print(f"Run date: {run_date}")
print(f"Dropped rows: {dropped_count}")
print(f"Drop rate: {drop_rate:.2%}")
print(f"Quality status: {quality_status}")

# COMMAND ----------

#task value
dbutils.jobs.taskValues.set(
    key="quality_status",
    value=quality_status
)