
from sqlalchemy import create_engine, text

# 1. Create a database engine
engine = create_engine("sqlite:///practice.db", echo=True)

# 2. Create a table and insert a record
with engine.begin() as connection:
    connection.execute(
        text("""
            CREATE TABLE IF NOT EXISTS services (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                environment TEXT NOT NULL
            )
        """)
    )

    connection.execute(
        text("""
            INSERT INTO services (name, environment)
            VALUES (:name, :environment)
        """),
        {"name": "Payment Service", "environment": "Production"},
    )

# 3. Retrieve records
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM services")
    )

    for row in result:
        print(row)

engine.dispose()
