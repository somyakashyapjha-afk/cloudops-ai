
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


# 1. Create the database engine
engine = create_engine("sqlite:///practice.db", echo=True)


# 2. Create the base class
class Base(DeclarativeBase):
    pass


# 3. Define our ORM model
class Incident(Base):
    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    priority: Mapped[str] = mapped_column(String(10))
    status: Mapped[str] = mapped_column(String(20))


# 4. Create the database table
Base.metadata.create_all(engine)


# 5. Create and save an incident
with Session(engine) as session:
    incident = Incident(
        title="High CPU usage",
        priority="P1",
        status="Open",
    )

    session.add(incident)
    session.commit()

    print("Incident saved successfully!")

# 6. Retrieve incidents
with Session(engine) as session:
    incidents = session.query(Incident).all()

    for incident in incidents:
        print(
            incident.id,
            incident.title,
            incident.priority,
            incident.status,
        )

engine.dispose()
