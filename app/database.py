#database
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os 

# Usamos 'db' como el nombre del host porque así se llamará el servicio de la base de datos en Docker Compose.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://chpalma:cisco@localhost:5432/chpalma_db")
print(f"DEBUG: DATABASE_URL being used: {DATABASE_URL}")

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