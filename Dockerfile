FROM python:3.14

WORKDIR /code

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

WORKDIR /code/app
EXPOSE 8000

ENTRYPOINT [ "fastapi", "dev", "main.py", "--host", "0.0.0.0", "--port", "8000" ]
