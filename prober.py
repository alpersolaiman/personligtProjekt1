import os
import time

import httpx
import psycopg


def probe(url):
    try:
        start = time.perf_counter()
        response = httpx.get(url, timeout=5.0, follow_redirects=True)
        end = time.perf_counter()

        duration_ms = round((end - start) * 1000)
        status_code = response.status_code
        succeeded = 200 <= status_code <= 299
        return succeeded, duration_ms, status_code, None

    except httpx.RequestError as error:
        return False, None, None, str(error)


def main():

        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            rows = conn.execute("SELECT id, url FROM website_targets WHERE is_active").fetchall()

        for target_id, url in rows:
            succeeded, duration_ms, status_code, error = probe(url)
            print(url, succeeded, duration_ms, status_code, error)

        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            conn.execute(
                "INSERT INTO measurements_of_websites (target_id, succeeded, duration_ms, status_code, error) VALUES (%s, %s, %s, %s, %s)",
                (target_id, succeeded, duration_ms, status_code, error),
            )

if __name__ == "__main__":
    main()  


