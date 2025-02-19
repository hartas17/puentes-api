# docker/api/Dockerfile

# Usa la imagen oficial de Python
FROM python:3.10
RUN echo "Dockerfile is being executed"
# Establece el directorio de trabajo dentro del contenedor
COPY . /app

WORKDIR /app

# Copia los archivos de requerimientos y los instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación

# Expone el puerto 8000
EXPOSE 8000

# Comando para correr la aplicación
CMD ["uvicorn", "app.server:app", "--host", "0.0.0.0", "--port", "8000"]
