"""database.py - configuración de SQLAlchemy y helper para URI de Postgres"""
import os
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()

def get_db_uri():
    """Construye la URI de conexión a Postgres usando variables de entorno"""
    user = os.getenv('DB_USER', 'postgres')
    pwd = os.getenv('DB_PASSWORD', '')
    host = os.getenv('DB_HOST', 'localhost')
    port = os.getenv('DB_PORT', '5432')
    name = os.getenv('DB_NAME', 'miapp')
    # Usamos psycopg2 driver
    return f'postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{name}'
