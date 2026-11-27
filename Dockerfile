# Imagen base oficial de Python para contenerizar la aplicacion web
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor Docker
WORKDIR /app

# Copiar e instalar dependencias del proyecto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el codigo fuente de la aplicacion
COPY . .

# Exponer el puerto por defecto de Django y arrancar el servidor
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
