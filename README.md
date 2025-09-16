# Pipeline Test

This is a sample Django application that integrates with Temporal.

## Running with Docker

This is the recommended way to run the application for development.

**Prerequisites:**
- Docker
- Docker Compose

**Instructions:**

1.  **Build and start all services:**
    ```bash
    docker-compose up --build
    ```

    This will:
    - Build the Docker image for the application.
    - Start the Temporal server, Django server, and Temporal worker.
    - Run the script to schedule the cron workflow.

2.  **Access the services:**
    - **Django API:** [http://localhost:8000/pipeline_runner/calculate/](http://localhost:8000/pipeline_runner/calculate/)
    {"x":1, "y": 4} POST
    - **Temporal Web UI:** [http://localhost:8233/](http://localhost:8233/)

### =============== Manual Local Setup ===============

### Run django
`python manage.py runserver`

### Run temporal
`docker run --rm -p 7233:7233 -p 8233:8233 temporalio/temporal server start-dev --ip 0.0.0.0`

### Run worker
`python -m pipeline_runner.temporal.worker`

### Run scheduler
`python -m pipeline_runner.temporal.run_schedule`


