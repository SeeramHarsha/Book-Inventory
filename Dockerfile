# Use the official Python image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port (Cloud Run sets PORT env var)
# Note: Cloud Run automatically maps the PORT env var to 8080 by default
ENV PORT 8080

# Run the application using Gunicorn
# Using 1 worker and 8 threads for a lightweight but responsive setup
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 app:app
