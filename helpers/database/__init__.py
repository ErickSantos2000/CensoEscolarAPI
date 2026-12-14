import os

import psycopg
from flask import g
from flask_sqlalchemy import SQLAlchemy
from psycopg.rows import dict_row
from sqlalchemy import URL
from sqlalchemy.orm import DeclarativeBase

from helpers.application import app

# Define a classe Base que servirá de molde para
#  todos os seus modelos tabelas mapeadas como classes Python
class Base(DeclarativeBase):
    pass

# Configuração do Flask-SQLAlchemy lado ORM
app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
# Monta a string de conexão de forma segura usando credenciais guardadas em variáveis de ambiente
    "postgresql",
    username=os.environ.get("DB_USER"),
    password=os.environ.get("DB_PASSWORD"),
    host=os.environ.get("DB_HOST"),
    port=os.environ["DB_PORT"],
    database=os.environ.get("DB_NAME"),
)

# instancia o gerenciador do ORM e o vincula a aplicação Flask (app).
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# def get_conn():
#     if "db" not in g:
#         # Mantém a conexão usada pelos repositories ainda não migrados para ORM.
#         g.db = psycopg.connect(
#             host=os.environ["DB_HOST"],
#             port=os.environ["DB_PORT"],
#             dbname=os.environ["DB_NAME"],
#             user=os.environ["DB_USER"],
#             password=os.environ["DB_PASSWORD"],
#             row_factory=dict_row,
#         )
#     return g.db
#
#
#
# @app.teardown_appcontext
# def close_conn(exception):
#     conn = g.pop("db", None)
#     if conn is not None:
#         conn.close()