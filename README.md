# Flask Hello World

A minimal Flask application with Docker and CircleCI CI/CD pipeline.

## Clone repository
```
git clone https://github.com/billumi/flask-hello-world-with-circleci-cicd.git
cd  flask-hello-world-with-circleci-cicd
```

## Create and activate virtual environment
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

```

## Run Locally

```
python app.py
```


Visit: http://localhost:5000

## Run Tests

```
pytest
```


## Docker Build

```
docker build -t flask-hello-world .
docker run -p 5000:5000 flask-hello-world
```


## CI/CD

CircleCI runs:

1. Unit tests  
2. Docker build  



