import os

import psycopg
from fastapi import FastAPI
from psycopg.rows import dict_row
from pydantic import BaseModel

app = FastAPI()


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/targets")
def targets():
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(
            "SELECT id, name, url, is_active FROM website_targets ORDER BY id"
        ).fetchall()


class NewTarget(BaseModel):
    name: str
    url: str


@app.post("/targets", status_code=201)
def create_target(target: NewTarget):
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(
            "INSERT INTO website_targets (name, url) VALUES (%s, %s) RETURNING id, name, url, is_active, added_at",
            (target.name, target.url),
        ).fetchone()
