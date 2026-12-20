# Databricks notebook source
CATALOG = "workspace"
SCHEMA = "delivery_homework"

spark.sql(f"USE CATALOG {CATALOG}")
spark.sql(f"USE SCHEMA {SCHEMA}")

RAW_VOL = f"/Volumes/{CATALOG}/{SCHEMA}/raw"
DELIVERIES_DIR = f"{RAW_VOL}/deliveries"
RESTAURANTS_PATH = f"{RAW_VOL}/restaurants.csv"

print(f"Catalog: {CATALOG}")
print(f"Schema: {SCHEMA}")
print(f"Raw: {RAW_VOL}")

# COMMAND ----------

display(dbutils.fs.ls(DELIVERIES_DIR))
