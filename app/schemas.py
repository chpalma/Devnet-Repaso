# /Users/chpalma/Desktop/Devnet/DEVNET-REPASO/app/schemas.py
from pydantic import BaseModel

# Esquema base para un Topic
# Define los atributos comunes que un Topic tendrá
class TopicBase(BaseModel):
    name: str # El nombre del topic es una cadena de texto

# Esquema para crear un nuevo Topic
# Hereda de TopicBase, no añade atributos adicionales por ahora
class TopicCreate(TopicBase):
    pass

# Esquema para actualizar un Topic
# Hereda de TopicBase, no añade atributos adicionales por ahora
class TopicUpdate(TopicBase):
    pass

# Esquema para un Topic tal como se leerá de la base de datos
# Incluye el 'id' que es generado por la DB
class Topic(TopicBase):
    id: int # El ID del topic es un entero

    # Configuración de Pydantic para trabajar con modelos ORM de SQLAlchemy
    class Config:
        from_attributes = True # Permite que Pydantic lea los datos directamente de un objeto ORM
        # Nota: En versiones anteriores de Pydantic (v1.x), esto era orm_mode = True