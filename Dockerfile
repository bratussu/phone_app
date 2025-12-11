FROM python:3.12.0-alpine

RUN pip install --no-cache-dir -U pip setuptools wheel && \
    pip install --no-cache-dir poetry~=1.8.0

COPY poetry.lock pyproject.toml poetry.toml ./
RUN poetry config virtualenvs.create false
RUN poetry install

COPY ./app /app

WORKDIR /app
