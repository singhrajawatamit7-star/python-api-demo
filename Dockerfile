# Use official Python lightweight runtime
FROM python:3.13-slim

# Set work directory
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code files
COPY api_demo.py .
COPY README.md .

# Define execution command
CMD ["python", "api_demo.py"]
