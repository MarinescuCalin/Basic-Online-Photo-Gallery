# Use the official Python image from the Docker Hub
FROM python:3.9-alpine

# Set the working directory
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Create uploads and thumbnails directories with the appropriate permissions
RUN mkdir -p /app/uploads && chmod -R 777 /app/uploads
RUN mkdir -p /app/static/thumbnails && chmod -R 777 /app/static/thumbnails

# Make port 5000 available to the world outside this container
EXPOSE 5000

# Define environment variable
ENV NAME PhotoGallery

# Run app.py when the container launches
CMD ["python", "app.py"]