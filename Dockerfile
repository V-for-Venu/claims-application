FROM python:3.14

WORKDIR /app

COPY requirements.txt .

RUN pip install -r --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

ENTRYPOINT [ "fastapi", "dev", "main.py", "--port", "8000" ]