from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import pandas as pd
import nh3

Base = declarative_base()
engine = create_engine('sqlite:///igs_data.db', connect_args={"check_same_thread": False})

class CensusTract(Base):
    __tablename__ = 'census_tracts'
    id = Column(Integer, primary_key=True)
    census_tract = Column(String, unique=True)
    inclusion_score = Column(Float)
    growth_score = Column(Float)
    economy_score = Column(Float)
    community_score = Column(Float)

Base.metadata.create_all(engine)

def init_db():
    df = pd.read_csv("igs_data.csv", dtype={"census_tract": str})
    with sessionmaker(bind=engine)() as session:
        existing_tracts = {row.census_tract for row in session.query(CensusTract.census_tract).all()}
        for _, row in df.iterrows():
            clean_tract = nh3.clean(str(row["census_tract"]))
            if clean_tract not in existing_tracts:
                tract = CensusTract(
                    census_tract=clean_tract,
                    inclusion_score=float(row["inclusion_score"]),
                    growth_score=float(row["growth_score"]),
                    economy_score=float(row["economy_score"]),
                    community_score=float(row["community_score"])
                )
                session.add(tract)
        session.commit()

def get_db():
    db = sessionmaker(bind=engine)()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    init_db()