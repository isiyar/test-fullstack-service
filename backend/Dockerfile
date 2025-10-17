FROM python:3.13-slim

RUN mkdir /code

WORKDIR /code

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN pip install poetry

COPY . .

RUN poetry config virtualenvs.create false

RUN poetry lock --no-interaction --no-ansi

RUN poetry install --no-interaction --no-ansi --no-root

EXPOSE 8080

RUN chmod +x start.sh