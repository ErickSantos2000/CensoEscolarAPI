import os

import psycopg
from flask import g
from flask_sqlalchemy import SQLAlchemy
from psycopg.rows import dict_row
from sqlalchemy import URL
from sqlalchemy.orm import DeclarativeBase

from helpers.application import app


class Base(DeclarativeBase):
    pass


app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
    "postgresql+psycopg",
    username=os.environ.get("DB_USER"),
    password=os.environ.get("DB_PASSWORD"),
    host=os.environ.get("DB_HOST"),
    port=int(os.environ["DB_PORT"]) if os.environ.get("DB_PORT") else None,
    database=os.environ.get("DB_NAME"),
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(model_class=Base)
db.init_app(app)

def get_conn():
    if "db" not in g:
        # Mantém a conexão usada pelos repositories ainda não migrados para ORM.
        g.db = psycopg.connect(
            host=os.environ["DB_HOST"],
            port=os.environ["DB_PORT"],
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            row_factory=dict_row,
        )
    return g.db



@app.teardown_appcontext
def close_conn(exception):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()