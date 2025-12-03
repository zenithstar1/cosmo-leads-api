FROM python:3.10

# Work directory inside the container
WORKDIR /app

# Copy dependency file and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your actual code
COPY . .

# Expose the port
EXPOSE 7860

# Run the app
CMD ["python", "app.py"]