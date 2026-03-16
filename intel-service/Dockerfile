FROM python:3.11-slim

WORKDIR /app

COPY ./intel-service/requirements.txt /app

RUN pip install -r requirements.txt

COPY ./intel-service /app

COPY ./shared /app/shared

CMD [ "python", "-m", "app.main" ]