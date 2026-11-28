from time import sleep
import os

from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base
engine=create_engine(os.environ['POSTGRES_CONNECT_URI'])

Base = declarative_base()

class IMUserEntry(Base):
    from sqlalchemy import Column, String, BigInteger
    __tablename__ = "im_users"

    id = Column(String, primary_key=True)
    password = Column(String, nullable=False) # not the password, the hex hash

class IMSessionEntry(Base):
    __tablename__ = "im_sessions"
    from sqlalchemy import Column, String, BigInteger, DateTime
    id = Column(BigInteger, primary_key=True)
    user_name = Column(String, nullable=False)
    expiry = Column(DateTime(timezone=True), nullable=False)

Base.metadata.create_all(engine)

while True:
    print("cleaning")
    with engine.connect() as conn:
        conn.begin()
        conn.execute(text("DELETE FROM im_sessions WHERE expiry <= NOW()"))
        conn.commit()
    sleep(100)
