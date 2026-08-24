from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
from pydantic import BaseModel
import sqlite3

app = FastAPI(title="AuraCare AI Backend", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def init_db():
    conn = sqlite3.connect("auracare.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            temperature TEXT,
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

class HealthData(BaseModel):
    patient_name: str
    temperature: str
    notes: str

@app.post("/api/save-record")
def save_health_record(data: HealthData):
    try:
        conn = sqlite3.connect("auracare.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO health_records (patient_name, temperature, notes) VALUES (?, ?, ?)",
            (data.patient_name, data.temperature, data.notes)
        )
        conn.commit()
        conn.close()
        return {"status": "success", "message": "Data securely saved to backend database!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/records")
def get_records():
    try:
        conn = sqlite3.connect("auracare.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM health_records")
        rows = cursor.fetchall()
        conn.close()
        
        records = []
        for row in rows:
            records.append({
                "id": row[0],
                "patient_name": row[1],
                "temperature": row[2],
                "notes": row[3]
            })
        return {"records": records}
    except Exception as e:
        return {"error": str(e)}