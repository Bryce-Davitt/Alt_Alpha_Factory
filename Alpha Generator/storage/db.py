from sqlalchemy import create_engine, Column, Integer, String, Float, Date, MetaData, Table

engine = create_engine('sqlite:///alpha_factory.db')
metadata = MetaData()

features = Table('features', metadata,
    Column('id', Integer, primary_key=True),
    Column('date', Date),
    Column('ticker', String),
    Column('sentiment', Float),
    Column('trend_score', Float),
    Column('trend_score_rolling', Float),
    Column('ceo_sentiment', Float),
    Column('alpha', Float)
)

def init_db():
    metadata.create_all(engine) 