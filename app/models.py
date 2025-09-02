#Debemos definir el modelo de la tabla
#Este archivo le dice a SQLAlchemy cómo es la tabla topics en la base de datos.

from sqlalchemy import Column, Integer, String
from .database import Base

class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    
