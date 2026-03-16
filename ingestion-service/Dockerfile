FROM python:3.11-slim

WORKDIR /app

COPY ./ingestion-service/requirements.txt /app

RUN pip install -r requirements.txt

COPY ./ingestion-service /app

CMD [ "python", "-m", "simulator" ]