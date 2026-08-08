from sqlalchemy import create_engine
from urllib.parse import quote_plus

def get_connection():
    username = "root"
    password = quote_plus("Kumar@9151")
    host = "localhost"
    port = 3306
    database = "brickview"
    engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")
    return engine