# 1. Use a small Python base
FROM python:3.13-slim-bookworm

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy your actual code
COPY . .

# 5. Start the FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]