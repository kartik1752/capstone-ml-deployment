# Capstone Project: Country-Level Demand Prediction

This project demonstrates an end-to-end AI workflow:
- API with FastAPI
- Unit tests for API, model, and logging
- Monitoring system
- Data ingestion script
- EDA with visualizations
- Docker containerization

## Run Locally
```bash
uvicorn app.main:app --reload
```

## Run Tests
```bash
./run_tests.sh
```

## Docker Build
```bash
docker build -t capstone-app .
docker run -p 8000:8000 capstone-app
```
