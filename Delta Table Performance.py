# Databricks notebook source
spark.sql("""
CREATE TABLE IF NOT EXISTS main.default.delta_perf_test_timing (
    id LONG,
    ts TIMESTAMP
)
USING DELTA
""")


# COMMAND ----------

from datetime import datetime
import time

# ---------------- CONFIG ----------------
ITERATIONS = 50
TABLE_NAME = "main.default.delta_perf_test_timing"

read_times = []
write_times = []

job_start = time.perf_counter()
print("Job started at:", datetime.now())

# ----------------------------------------
for i in range(ITERATIONS):

    # ---------- READ ----------
    read_start = time.perf_counter()

    df = spark.sql(f"SELECT MAX(ts) FROM {TABLE_NAME}")
    _ = df.first()[0]   # materialize

    read_end = time.perf_counter()
    read_times.append(read_end - read_start)

    # ---------- WRITE ----------
    write_start = time.perf_counter()

    spark.sql(f"""
        INSERT INTO {TABLE_NAME}
        VALUES ({i}, current_timestamp())
    """)

    write_end = time.perf_counter()
    write_times.append(write_end - write_start)

# ----------------------------------------
job_end = time.perf_counter()

total_time = job_end - job_start

print("===================================")
print(f"Total iterations        : {ITERATIONS}")
print(f"Total execution time    : {total_time:.3f} seconds")
print(f"Avg time per iteration  : {total_time / ITERATIONS:.4f} seconds")
print("-----------------------------------")
print(f"Avg READ time           : {sum(read_times)/ITERATIONS:.4f} seconds")
print(f"Avg WRITE time          : {sum(write_times)/ITERATIONS:.4f} seconds")
print(f"Max READ time           : {max(read_times):.4f} seconds")
print(f"Max WRITE time          : {max(write_times):.4f} seconds")
print("===================================")
