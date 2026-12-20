# Databricks notebook source
# MAGIC %run ./_config

# COMMAND ----------

dbutils.widgets.text("run_date", "2026-12-01")
run_date = dbutils.widgets.get("run_date")

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS quality_alerts (
# MAGIC     run_date STRING,
# MAGIC     quality_status STRING,
# MAGIC     message STRING,
# MAGIC     alert_time TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# Write a quality alert
spark.sql(f"""
    INSERT INTO quality_alerts
    VALUES (
        '{run_date}',
        'FAIL',
        'Data quality check failed',
        current_timestamp()
    )
""")

print(f"Quality alert created for {run_date}")

# COMMAND ----------

# Fail the task
raise Exception(f"Data quality check failed for {run_date}")