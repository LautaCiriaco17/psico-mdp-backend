import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import psycopg
from psycopg.rows import dict_row

DB_URL = os.getenv("DATABASE_URL")
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS","*").split(",")

app = FastAPI(title="Psico MDP API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=ALLOWED_ORIGINS, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

def db():
    return psycopg.connect(DB_URL, autocommit=True, row_factory=dict_row)

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/profesionales")
def listar_profesionales(especialidad: str | None = None, modalidad: str | None = None, barrio: str | None = None, max_fee: int | None = None):
    where, params = ["active = TRUE"], {}
    if especialidad:
        where.append("%(esp)s = ANY (string_to_array(specialties, ','))")
        params["esp"] = especialidad
    if modalidad:
        where.append("%(mod)s = ANY (string_to_array(modalities, ','))")
        params["mod"] = modalidad
    if barrio:
        where.append("LOWER(neighborhood)=LOWER(%(barrio)s)")
        params["barrio"] = barrio
    if max_fee:
        where.append("fee_from <= %(maxf)s")
        params["maxf"] = max_fee
    sql = f"SELECT slug,name,photo_url,short_bio,specialties,modalities,neighborhood,city,fee_from,whatsapp,email,plan,plan_order FROM professionals WHERE {' AND '.join(where)} ORDER BY plan_order DESC,created_at DESC"
    with db() as conn:
        rows = conn.execute(sql, params).fetchall()
    return {"ok": True, "items": rows}

@app.get("/p/{slug}")
def perfil(slug: str):
    with db() as conn:
        row = conn.execute("SELECT * FROM professionals WHERE slug=%(s)s AND active=TRUE LIMIT 1", {"s": slug}).fetchone()
    return {"ok": True, "item": row}
