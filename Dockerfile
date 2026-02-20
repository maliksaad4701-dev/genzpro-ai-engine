# Python ka base version use karein
FROM python:3.11-slim

# Container ke andar kaam karne ki jagah banayein
WORKDIR /app

# Requirements file copy karein aur libraries install karein
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Hamara main.py wala code copy karein
COPY . .

# Port 8000 ko open karein
EXPOSE 8000

# Server ko start karne ki command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]