#Generaremos el codigo que dictara la forma de los datos
#que la API va a enviar y a recibir.

from pydantic import BaseModel
from typing import Optional

#Esquema base...
#Contiene los campos mas comunes que se usan para crear como para leer datos.
class TopicBase(BaseModel):
    name: str

#Esquema para la creacion (POST)...
#Hereda de TopicBase. Se usara cuando un usuario envie datos para crear un nuevo topic.
class TopicCreate(TopicBase):
    pass # No necesitamos campos adicionales por ahora

#Esquema para la Actualizacion (PATCH)...
#Todos los campos son adicionales, para permitir actualizaciones parciales
class TopicUpdate(BaseModel):
    name: Optional[str] = None
    
#Esquema para lectura (GET)...
#Este es el modelo que se devolvera al cliente.
#Incliye campos que la base de datos genera, como el id.
class Topic(TopicBase):
    id: int

    #Configuracion para que Pydantic funcione con modelos ORM(SQLAlchemy)
    class Config:
        orm_mode = True

