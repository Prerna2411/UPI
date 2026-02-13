from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd

app = FastAPI(
    title="Part Request API",
    description="API to fetch part details from Excel sheet",
    version="1.0.0"
)

# ✅ CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Excel once at startup
FILE_PATH = "UPI_test.xlsx"

try:
    df = pd.read_excel(FILE_PATH)
except Exception as e:
    print("Error loading Excel:", e)
    df = pd.DataFrame()


class PartRequest(BaseModel):
    part_number: str


@app.post("/get-part-details")
def get_part_details(request: PartRequest):
    if df.empty:
        raise HTTPException(status_code=500, detail="Excel file not loaded")

    filtered = df[df["Part Numbers"].astype(str) == request.part_number]

    if filtered.empty:
        raise HTTPException(status_code=404, detail="Part number not found")

    return {
        "status": "success",
        "data": filtered.to_dict(orient="records")
    }


@app.get("/")
def health_check():
    return {"message": "API is running"}
