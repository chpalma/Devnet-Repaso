# /Users/chpalma/Desktop/Devnet/DEVNET-REPASO/app/database.py
import os

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base # <-- ¡Esta importación es crucial!
from sqlalchemy.orm import sessionmaker

# Configuración de la URL de la base de datos.
# Usamos variables de entorno para mayor flexibilidad y seguridad
# Cuando uses Docker Compose, 'db' será el nombre del servicio de la DB.

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://chpalma:cisco@localhost:5432/chpalma_db")
print(f"DEBUG: DATABASE_URL being used: {DATABASE_URL}") # Puedes quitar esta línea si quieres, pero no molesta

# Crear el motor de SQLAlchemy
engine = create_engine(DATABASE_URL)

# Crear una sesión local de la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # <-- ¡Ya corregimos autocommit aquí!

# Base declarativa para los modelos
Base = declarative_base() # <-- ¡Esta línea es la que probablemente falta o está mal!

# Función de utilidad para obtener una sesión de DB.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()