from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/library_management"
DATABASE_URL = "postgresql+psycopg2://library_management_eczv_user:0yj1XshzbVJWOZgO5tdezET02NAvoXZ2@dpg-dceh2pl9el5s73anq4ug-a.oregon-postgres.render.com/library_management_eczv"
engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()





