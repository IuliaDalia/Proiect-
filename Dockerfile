FROM python:3.9-slim

WORKDIR /app

COPY crypto_app.py .

ENTRYPOINT ["python", "crypto_app.py"]

CMD ["--help"]