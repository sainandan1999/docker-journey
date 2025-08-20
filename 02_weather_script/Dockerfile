# 1. use offical python base image
FROM python:3.11-slim

# 2.Set the working directory inside conatiner
WORKDIR /app

# 3. Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the app code
COPY weather.py .

## 5. Default command (can override later)
CMD [ "python","weather.py" ]