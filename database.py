from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/library_management"
# DATABASE_URL = "postgresql+psycopg2://library_management_8xur_user:SFWSFHj32UOnF6bqvOUuKH2Yq5v3MbuX@dpg-dcd52ru8bjmc73bbe9rg-a.oregon-postgres.render.com/library_management_8xur"
engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()





