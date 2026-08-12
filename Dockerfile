FROM python:3.14-slim

WORKDIR /app
COPY requirement.txt .
RUN pip install -r requirement.txt

copy . /app/

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

LABEL author="felix maloba"