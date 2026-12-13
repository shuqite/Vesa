# install slim python
FROM python:3.12-slim

# build essentials
RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential ffmpeg && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install requirements
RUN pip install --no-cache-dir poetry
ENV POETRY_VIRTUALENVS_CREATE=false
COPY pyproject.toml poetry.lock ./
RUN --mount=type=cache,target=/root/.cache/pypoetry \
    --mount=type=cache,target=/root/.cache/pip \
    poetry install --no-interaction --no-ansi --no-root --no-directory

COPY main.py ./
COPY src/ ./src/

CMD ["python", "main.py"]
