from fastapi import FastAPI
from pydantic import BaseModel
from input import fuzzy_mamdani

# --- FASTAPI INIT ---
app = FastAPI()

# --- INPUT MODEL ---
class Params(BaseModel):
    nilai_kognitif: float
    nilai_afektif: float
    nilai_psikomotorik: float

# --- FUZZY FUNCTIONS (copy dari skrip sebelumnya) ---
# pastikan fungsi fuzzy_mamdani dan semua dependensinya ada di file yang sama
# atau diimport dari module terpisah
# fuzzy_mamdani(nilai_kognitif, nilai_afektif, nilai_psikomotorik)
# akan mengembalikan crisp output + keputusan

# --- ENDPOINT POST ---
@app.post("/calculate-fuzzy-score")
async def penilaian_fuzzy(params: Params):
    # panggil fuzzy_mamdani
    crisp, keputusan = fuzzy_mamdani(
        params.nilai_kognitif,
        params.nilai_afektif,
        params.nilai_psikomotorik
    )

    return {
        "status": "success",
        "output": keputusan
    }
# --- END OF FILE ---