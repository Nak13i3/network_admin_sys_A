FROM python:3.12-slim

WORKDIR /app

RUN pip install fastapi[standard] pymongo

COPY fastapi/ /app/

CMD ["fastapi", "run", "main.py", "--host", "0.0.0.0", "--port", "8000"]