import os
import psycopg

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    rows = conn.execute("SELECT id, url FROM website_targets WHERE is_active").fetchall()

for id, url in rows:
    print(id, url)