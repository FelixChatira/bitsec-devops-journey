FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

COPY wheelhouse312/ ./wheelhouse/

RUN pip install --no-index --find-links=./wheelhouse -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]
