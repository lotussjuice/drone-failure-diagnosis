from flask import Flask, render_template, request
import sqlite3
import json
from datetime import datetime
import os

app = Flask(__name__)
ruta_bdd = "base_conocimiento.json"

# Cargar base de conocimientos
def cargar():
    if not os.path.exists(ruta_bdd):
        raise FileNotFoundError("Ruta especificada no encontrada")
    with open(ruta_bdd, "r", encoding="utf-8") as f:
        return json.load(f)

base_conocimiento = cargar()
hechos = base_conocimiento["hechos"]
reglas = base_conocimiento["reglas"]

# Inicializar DB
def init_db():
    with sqlite3.connect("diagnosticos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS diagnosticos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                numero_dron TEXT,
                notas TEXT,
                diagnostico TEXT
            )
        """)
        conn.commit()

# Guardar diagnóstico
def guardar_diagnostico(numero_dron, notas, diagnostico):
    with sqlite3.connect("diagnosticos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO diagnosticos (fecha, numero_dron, notas, diagnostico)
            VALUES (?, ?, ?, ?)
        """, (datetime.now().isoformat(), numero_dron, ", ".join(notas), diagnostico))
        conn.commit()

# Motor de inferencia
def inferir(notas_dron):
    notas_dron = set(notas_dron)
    diagnosticos = []
    for regla in reglas:
        if set(regla["hechos"]).issubset(notas_dron):
            diagnosticos.append({
                "titulo": regla["titulo"],
                "diagnostico": regla["diagnostico"]
            })
    if not diagnosticos:
        return [{"titulo": "Sin coincidencias", "diagnostico": "No se encontró un diagnóstico acorde."}]
    return diagnosticos

# Rutas
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        numero_dron = request.form.get("numero_dron")
        seleccionados = request.form.getlist("hechos")
        diagnosticos = inferir(seleccionados)
        resumen = "; ".join([d["titulo"] for d in diagnosticos])
        guardar_diagnostico(numero_dron, seleccionados, resumen)
        return render_template("resultado.html", diagnosticos=diagnosticos, hechos=seleccionados, numero_dron=numero_dron)
    return render_template("index.html", hechos=hechos)

@app.route("/historial")
def historial():
    with sqlite3.connect("diagnosticos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT fecha, numero_dron, notas, diagnostico FROM diagnosticos ORDER BY id DESC")
        registros = cursor.fetchall()
    return render_template("historial.html", registros=registros)

@app.route("/borrar_historial", methods=["POST"])
def borrar_historial():
    with sqlite3.connect("diagnosticos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM diagnosticos")
        conn.commit()
    return historial()

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
