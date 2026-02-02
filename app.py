from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# 1. Definice datového modelu (Maturitní okruh 19 - Datové formáty/JSON) [cite: 136]
class Student(BaseModel):
    jmeno: str
    prijmeni: str
    znamky: List[int]

# 2. Jednoduchý GET endpoint (Maturitní okruh 4 - HTTP metody) [cite: 33]
@app.get("/")
def home():
    return {"message": "API běží", "docs": "/docs"}

# 3. Endpoint s parametrem v URL - Výpočet faktoriálu (Maturitní okruh 6 - Algoritmy) [cite: 47]
@app.get("/tools/factorial/{cislo}")
def vypocet_faktorialu(cislo: int):
    if cislo < 0:
        raise HTTPException(status_code=400, detail="Číslo nesmí být záporné")
    vysledek = 1
    for i in range(1, cislo + 1):
        vysledek *= i
    return {"vstup": cislo, "faktorial": vysledek}

# 4. POST endpoint s JSON tělem - Práce s daty (Maturitní okruh 12 - Validace) [cite: 89]
@app.post("/tools/analyze-student")
def analyza_studenta(student: Student):
    if not student.znamky:
        return {"chyba": "Žádné známky"}
    
    prumer = sum(student.znamky) / len(student.znamky)
    prospel = prumer <= 4.4 and 5 not in student.znamky
    
    # Vracíme JSON (Maturitní okruh 18 - JSON) [cite: 137]
    return {
        "student": f"{student.jmeno} {student.prijmeni}",
        "prumer": round(prumer, 2),
        "prospel": prospel
    }

# Spuštění: uvicorn nazev_souboru:app --reloadfrom fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# 1. Definice datového modelu (Maturitní okruh 19 - Datové formáty/JSON) [cite: 136]
class Student(BaseModel):
    jmeno: str
    prijmeni: str
    znamky: List[int]

# 2. Jednoduchý GET endpoint (Maturitní okruh 4 - HTTP metody) [cite: 33]
@app.get("/")
def home():
    return {"message": "API běží", "docs": "/docs"}

# 3. Endpoint s parametrem v URL - Výpočet faktoriálu (Maturitní okruh 6 - Algoritmy) [cite: 47]
@app.get("/tools/factorial/{cislo}")
def vypocet_faktorialu(cislo: int):
    if cislo < 0:
        raise HTTPException(status_code=400, detail="Číslo nesmí být záporné")
    vysledek = 1
    for i in range(1, cislo + 1):
        vysledek *= i
    return {"vstup": cislo, "faktorial": vysledek}

# 4. POST endpoint s JSON tělem - Práce s daty (Maturitní okruh 12 - Validace) [cite: 89]
@app.post("/tools/analyze-student")
def analyza_studenta(student: Student):
    if not student.znamky:
        return {"chyba": "Žádné známky"}
    
    prumer = sum(student.znamky) / len(student.znamky)
    prospel = prumer <= 4.4 and 5 not in student.znamky
    
    # Vracíme JSON (Maturitní okruh 18 - JSON) [cite: 137]
    return {
        "student": f"{student.jmeno} {student.prijmeni}",
        "prumer": round(prumer, 2),
        "prospel": prospel
    }

# Spuštění: uvicorn nazev_souboru:app --reload