FROM python:3.14

WORKDIR /app

COPY requirements.txt .

RUN pip install -r --no-cache-dir -r requirements.txt

COPY . .

ENTRYPOINT [ "fastapi", "run" ]