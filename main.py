from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------- DATA --------
data = [
    {"area": "Shivajinagar", "surface": "Concrete", "green": 10, "temp": 44},
    {"area": "Aundh", "surface": "Green", "green": 40, "temp": 31},
    {"area": "Baner", "surface": "Concrete", "green": 15, "temp": 42},
    {"area": "Hadapsar", "surface": "Concrete", "green": 12, "temp": 43},
    {"area": "Wakad", "surface": "Concrete", "green": 18, "temp": 41},
    {"area": "Hinjewadi", "surface": "Concrete", "green": 14, "temp": 43},
    {"area": "Kothrud", "surface": "Mixed", "green": 25, "temp": 37},
    {"area": "Bavdhan", "surface": "Green", "green": 45, "temp": 32},
    {"area": "Pashan", "surface": "Green", "green": 42, "temp": 31},
    {"area": "Balewadi", "surface": "Concrete", "green": 20, "temp": 41},
    {"area": "Pimpri", "surface": "Concrete", "green": 18, "temp": 41},
    {"area": "Bhosari", "surface": "Concrete", "green": 12, "temp": 43},
    {"area": "Viman Nagar", "surface": "Concrete", "green": 15, "temp": 42},
    {"area": "Kalyani Nagar", "surface": "Concrete", "green": 18, "temp": 41},
    {"area": "Koregaon Park", "surface": "Green", "green": 35, "temp": 34},
    {"area": "Mundhwa", "surface": "Concrete", "green": 20, "temp": 41},
    {"area": "Yerwada", "surface": "Concrete", "green": 16, "temp": 42},
    {"area": "Swargate", "surface": "Concrete", "green": 10, "temp": 44},
    {"area": "Kondhwa", "surface": "Concrete", "green": 18, "temp": 41},
    {"area": "Undri", "surface": "Green", "green": 48, "temp": 32},
    {"area": "Tathawade", "surface": "Concrete", "green": 20, "temp": 41},
    {"area": "Chakan", "surface": "Concrete", "green": 12, "temp": 43}

]

# -------- QUICK SORT --------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]["temp"]
    left = [x for x in arr[:-1] if x["temp"] >= pivot]
    right = [x for x in arr[:-1] if x["temp"] < pivot]
    return quick_sort(left) + [arr[-1]] + quick_sort(right)

# -------- ROUTES --------

@app.get("/")
def home():
    return {"status": "Running"}

@app.get("/data")
def get_data():
    return data

@app.get("/areas")
def get_areas():
    return [d["area"] for d in data]

@app.get("/sort")
def sort_data():
    return quick_sort(data)

@app.get("/search")
def search(threshold: int = 40):
    return [d for d in data if d["surface"] == "Concrete" and d["temp"] > threshold]

@app.get("/cool")
def cool(canopy: float = 0.1, factor: float = 0.2):
    result = []
    delta = canopy * factor * 100

    for d in data:
        result.append({
            "area": d["area"],
            "before": d["temp"],
            "after": round(d["temp"] - delta, 2)
        })

    return result

@app.get("/correlation")
def correlation():
    temps = np.array([d["temp"] for d in data])
    greens = np.array([d["green"] for d in data])
    corr = np.corrcoef(greens, temps)[0, 1]
    return {"correlation": round(float(corr), 3)}

@app.get("/area")
def get_area(name: str):
    return [d for d in data if d["area"] == name]