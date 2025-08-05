# Use Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy files to container
COPY . .

# Run the Python script
CMD ["python", "light_control.py"]
