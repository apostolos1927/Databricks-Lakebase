# Databricks notebook source
import psycopg2
import time
from datetime import datetime

ITERATIONS = 50

conn = psycopg2.connect(
    host="...",
    dbname="...",
    user="...",
    password="...",
    sslmode="require"
)

read_times = []
write_times = []

print("Job started at:", datetime.now())

with conn:
    with conn.cursor() as cur:

        for i in range(1, ITERATIONS + 1):

            # ---------- READ ----------
            read_start = time.perf_counter()

            cur.execute("SELECT MAX(ts) FROM public.watermark_perf_test")
            _ = cur.fetchone()[0]

            read_end = time.perf_counter()
            read_times.append(read_end - read_start)

            # ---------- WRITE ----------
            write_start = time.perf_counter()

            cur.execute(
                "INSERT INTO public.watermark_perf_test (id, ts) VALUES (%s, %s)",
                (i, datetime.now())
            )

            conn.commit()

            write_end = time.perf_counter()
            write_times.append(write_end - write_start)

# ---------- RESULTS ----------
total_read = sum(read_times)
total_write = sum(write_times)

print("===================================")
print(f"Total iterations       : {ITERATIONS}")
print(f"Avg READ time (sec)    : {total_read / ITERATIONS:.6f}")
print(f"Avg WRITE time (sec)   : {total_write / ITERATIONS:.6f}")
print(f"Max READ time (sec)    : {max(read_times):.6f}")
print(f"Max WRITE time (sec)   : {max(write_times):.6f}")
print("===================================")

conn.close()


