FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Change this to match what port your Flask app actually uses
# If app.py uses port 3000: EXPOSE 3000
# If app.py uses port 8080: EXPOSE 8080
EXPOSE 3000

# Fix the CMD syntax - need brackets
CMD ["python", "app.py"]