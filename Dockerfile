# 1. Use an official Python runtime as a parent image (The OS)
FROM python:3.11-slim

# 2. Set the working directory in the container
WORKDIR /app

# 3. Copy the requirements file into the container
COPY requirements.txt .

# 4. Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application code
COPY . .

# 6. Run the entire pipeline when the container starts
CMD ["sh", "-c", "python src/scripts/ingest_data.py && python src/scripts/processing.py && python src/scripts/analysis.py && python src/scripts/visualize.py"]