FROM python:3.14.7-trixie

WORKDIR /app

# Instalar dependências do sistema necessárias para compilação e zip
RUN apt-get update && apt-get install -y zip unzip && rm -rf /var/lib/apt/lists/*

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
