
# /Users/chpalma/Desktop/Devnet/DEVNET-REPASO/app/Dockerfile
FROM python:3.9-slim-buster

# Establece el directorio de trabajo dentro del contenedor.
# Aquí es donde se copiará el contenido de tu aplicación como un paquete.
WORKDIR /usr/src/app_root

# Copia el archivo requirements.txt desde el contexto de construcción (tu carpeta local 'app')
# al WORKDIR del contenedor.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el contenido del directorio local 'app' (el contexto de construcción)
# a una subcarpeta llamada 'app' dentro del WORKDIR del contenedor.
# Esto hace que 'app' sea un paquete explícito dentro del contenedor.
COPY . ./app

# Añade el WORKDIR al PYTHONPATH para que Python pueda encontrar el paquete 'app'.
ENV PYTHONPATH=/usr/src/app_root

# Comando para iniciar la aplicación FastAPI.
# Ahora, 'app.main:app' funciona porque 'app' es un paquete reconocido.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
