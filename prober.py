import os
import psycopg
import httpx
import time


with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    rows = conn.execute("SELECT id, url FROM website_targets WHERE is_active").fetchall()

for target_id, url in rows:
    
    try:
        start = time.perf_counter()

        response = httpx.get(url, timeout=5.0, follow_redirects=True)

        end = time.perf_counter()
        duration_ms = round((end - start) * 1000)

        print("URL nr:", url)
        print("website visited =", response.url)
        print("time elapsed =", duration_ms, "ms")
        print("status_code =", response.status_code)
        print()

    except httpx.RequestError as error:
        print("Failed, error:", error, "on url:", url)
        print()


