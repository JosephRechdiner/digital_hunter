FROM python:3.11-slim

WORKDIR /app

COPY ./attack-service/requirements.txt /app

RUN pip install -r requirements.txt

COPY ./attack-service /app

COPY ./shared /app/shared

CMD [ "python", "-m", "app.main" ]