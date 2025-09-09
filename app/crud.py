from sqlalchemy.orm import Session # Importamos la clase Session de SQLAlchemy
from . import models, schemas # importamos nuestros modelos y esquemas.

# Funcion para obtener un topic por su ID.
def get_topic(db: Session, topic_id: int):
    #Consulta la base de datos para encontrar un topic con el id especificado.
    return db.query(models.Topic).filter(models.Topic.id == topic_id).first()



#Funcion para obtener multiples topics.
def get_topics(db: Session, skip: int = 0, limit: int = 100):
    #Consulta todos los topics con opciones para paginacio (Saltar y limitar resultados)
    return db.query(models.Topic).offset(skip).limit(limit).all()


#Funcion para crear un nuevo topic.
def create_topic(db: Session, topic: schemas.TopicCreate):
    #Crear una instancia del modelo Topic con el nombre proporcionado
    db_topic = models.Topic(name = topic.name)
    #Añade el nuevo objeto a la sesion de la base de datos
    db.add(db_topic)
    # Confirma la transaccion (Guardar los cambios en la DB)
    db.commit()
    #Refresca el objeto para obtener el ID generado por la base de datos
    db.refresh(db_topic)
    return db_topic


#Funcion para actualizar un topic existente
def update_topic(db: Session, topic_id: int, topic: schemas.TopicUpdate):
    #Busca el topic por ID
    db_topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    if db_topic: #Si el topic existe
        #Actualiza el nombre del topic.
        db_topic.name = topic.name
        #Confirmamos transaccion
        db.commit()
        #Refresco¿amos el objeto para asegurar que los cambios se reflejan.
        db.refresh(db_topic)

    return db_topic #Devuelve el topic actualizado o None si no se encuentra.



#Funcion para eliminar a topic.
def delete_topic(db: Session, topic_id: int):
    #Busca el topic por ID.
    db_topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    if db_topic: #Si el topic existe
        #Elimina el objeto de la sesion
        db.delete(db_topic)
        #Confirma transaccion
        db.commit()
    return db_topic #Devuelve el topic eliminado o None si no se encontró.

