#database
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Usamos 'db' como el nombre del host porque así se llamará el servicio de la base de datos en Docker Compose.
DATABASE_URL = "postgresql://chpalma:cisco@db:5432/chpalma_db"

engine = create_engine(DATABASE_URL)

Sessionlocal = sessionmaker(autocomit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Función de dependencia para obtener una sesión de BD por cada petición a la API
def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()