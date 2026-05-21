FROM python:3.10-slim-buster  
#lightversion dockr image

#making a working directory
#metadata would be added in Dockerignore file
WORKDIR /app 

# Copy your application code
COPY . /app

# Install the dependencies
RUN pip install -r requirements.txt

# Expose the port FastAPI will run on
EXPOSE 5000

# Command to run the FastAPI app
CMD ["python3", "app.py"]
