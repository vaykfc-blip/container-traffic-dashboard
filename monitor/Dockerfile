FROM python:3.9-slim

WORKDIR /app

# This line installs requirements
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "dashboard.py"]