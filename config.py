import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()


def get_database_url():
    """优先使用直接的 DATABASE_URL；否则尝试从 Supabase 变量拼装；最后回退本地 SQLite。"""
    database_url = os.getenv('DATABASE_URL')
    if database_url:
        return database_url

    user = os.getenv('PG_DB_USER')
    password = os.getenv('PG_DB_PASSWORD')
    host = os.getenv('PG_DB_HOST')
    port = os.getenv('PG_DB_PORT', '5432')
    name = os.getenv('PG_DB_NAME')

    if user and password and host and name:
        return f"postgresql://{user}:{password}@{host}:{port}/{name}"

    return 'sqlite:///learning_platform.db'


class Config:
    SQLALCHEMY_DATABASE_URI = get_database_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY')
