from fastapi import FastAPI

app = FastAPI()

@app.get("/predict")
def predict(country: str):
    return {"country": country, "prediction": 123.45}

@app.get("/predict_all")
def predict_all():
    return {"predictions": {"IN": 123.45, "US": 234.56}}
