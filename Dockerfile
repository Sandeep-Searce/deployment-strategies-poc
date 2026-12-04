FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN pip install flask gunicorn
CMD exec gunicorn --bind :$PORT app:app
