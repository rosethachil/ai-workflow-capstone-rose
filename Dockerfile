FROM python:3.12-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir \
    flask \
    pandas \
    scikit-learn \
    matplotlib

EXPOSE 5000

CMD ["python", "src/app.py"]
