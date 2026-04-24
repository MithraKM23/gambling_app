
import mysql.connector
from mysql.connector import pooling
from config.settings import settings

# Optional: use connection pooling for efficiency
connection_pool = pooling.MySQLConnectionPool(
    pool_name="gambling_pool",
    pool_size=5,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    user=settings.DB_USER,
    password=settings.DB_PASSWORD,
    database=settings.DB_NAME,
    charset=settings.DB_CHARSET,
    autocommit=settings.DB_AUTOCOMMIT
)

def get_connection():
    """Get a connection from the pool."""
    return connection_pool.get_connection()
