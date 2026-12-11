
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

# 1. Load environment variables
load_dotenv()

# 2. Read database credentials
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# 3. Validate configuration
required_values = {
    "DB_HOST": DB_HOST,
    "DB_PORT": DB_PORT,
    "DB_NAME": DB_NAME,
    "DB_USER": DB_USER,
    "DB_PASSWORD": DB_PASSWORD
}

missing = [key for key, value in required_values.items() if not value]

if missing:
    raise ValueError(
        f"Missing database configuration: {missing}"
    )

# 4. Create database connection URL
DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# 5. Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# 6. Test database connection
def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT version();")
            )

            print("Database connected successfully!")
            print(result.scalar())

    except SQLAlchemyError as e:
        print("Database connection failed!")
        print(e)


if __name__ == "__main__":
    test_connection()
