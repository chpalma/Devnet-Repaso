from fastapi import FastAPI, Depends, HTTPException # Importa clases necesarias de FastAPI
from sqlalchemy.orm import Session # Importa Session para la inyección de dependencia de DB
from typing import List, Optional # Tipos para pistas de tipo (type hints)

from . import crud, models, schemas #Importa tus modulos crud, models y schemas.
from .database import SessionLocal, engine, get_db # Importa SessionLocal, engine y get_db desde database.py # <--- CORREGIDO

#Crea las tablas en la base de datos si no existen.
#Esto es útil para el primer arranque, en producción se usarían migraciones más robustas (ej. Alembic)
models.Base.metadata.create_all(bind=engine)

#Inicializa la aplicacion FastAPI.
app = FastAPI(title="DEVNET HOMEWORK API", version="1.0.0")

# Endpoint raíz para verificar que la API está funcionando
@app.get("/")
async def root():
    return {"message": "Welcome to the DEVNET Homework API! Check /docs for API endpoints."}

#HTTP GET endpoint para obtener todos los topics o uno por ID.
# response_model=List[schemas.Topic] Indica que la respuesta será una lista de objetos Topic según el esquema
@app.get("/topics/",response_model=List[schemas.Topic])
async def read_topics(skip: int=0, limit: int = 100, db: Session = Depends(get_db)):
    #Llama a la funcion get_topics de crud.py para obtener los datos.
    topics = crud.get_topics(db, skip=skip, limit=limit)
    return topics

# HTTP GET endpoint para obtener un topic específico por su ID
@app.get("/topics/{topic_id}", response_model=schemas.Topic)
async def read_topic(topic_id: int, db: Session = Depends(get_db)):
    #Llama a la funcion get_topic de crud.py
    db_topic = crud.get_topic(db, topic_id=topic_id)
    if db_topic is None:
        #Si el topic no se encuentra devuelve un error 404 not found.
        raise HTTPException(status_code=404, detail="Topic not found")
    return db_topic


# HTTP POST para crear un nuevo topic
# response_model=schemas.Topic indica que la respuesta será el objeto Topic creado
@app.post("/topics/", response_model=schemas.Topic)
async def create_topic_endpoint(topic: schemas.TopicCreate, db: Session = Depends(get_db)):
    # 'topic: schemas.TopicCreate' valida automáticamente los datos de entrada
    # existing_topic = db.query(models.Topic).filter(models.Topic.name == topic.name).first()
    # if existing_topic:
    #    raise HTTPException(status_code=400, detail="Topic with this name already exists")
    return crud.create_topic(db=db, topic=topic)



#HTTP PUT para actualizar un topic existente (remplazo completo).
@app.put("/topics/{topic_id}", response_model=schemas.Topic)
async def update_topic_endpoint(topic_id: int, topic: schemas.TopicUpdate, db: Session = Depends(get_db)):
    db_topic = crud.update_topic(db=db, topic_id=topic_id, topic=topic)
    if db_topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return db_topic



# HTTP PATCH para actualizar parcialmente un topic
# En esta implementación, se comporta de manera similar a PUT para simplificar.
# Una implementación real de PATCH solo actualizaría los campos proporcionados.
@app.patch("/topics/{topic_id}", response_model=schemas.Topic)
async def patch_topic_endpoint(topic_id: int, topic: schemas.TopicUpdate, db: Session = Depends(get_db)):
    db_topic = crud.update_topic(db=db, topic_id=topic_id, topic=topic)
    if db_topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return db_topic



#HTTP DELETE para eliminar un topic.
@app.delete("/topics/{topic_id}")
async def delete_topic_endpoint(topic_id: int, db: Session = Depends(get_db)):
    db_topic = crud.get_topic(db, topic_id=topic_id) #Primero verificar si existe.
    if db_topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    crud.delete_topic(db=db, topic_id=topic_id) #Si existe, lo elimina.
    return {"message":"Topic deleted successfully"}

