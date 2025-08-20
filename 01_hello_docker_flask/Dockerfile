# 1. use offical python base Iamge
FROM  python:3.11-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the app code
COPY app.py .

# 5. Expose port 5000
EXPOSE 5000

# 6. Command to run app
CMD [ "python","app.py" ]
