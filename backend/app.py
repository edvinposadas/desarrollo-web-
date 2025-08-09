"""
Backend de la aplicación de gestión de retos
Usa Flask + PostgreSQL
Provee API REST para el CRUD de retos, filtrado por categoría y dificultad,
y actualización de estado.
"""

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Cargar variables de entorno (.env)
from dotenv import load_dotenv
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Configuración de la base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Modelo de Reto
class Reto(db.Model):
    __tablename__ = "retos"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.String(500), nullable=False)
    categoria = db.Column(db.String(100), nullable=False)
    dificultad = db.Column(db.String(50), nullable=False)
    estado = db.Column(db.String(50), nullable=False, default="pendiente")

# Crear tablas si no existen
with app.app_context():
    db.create_all()

# Listar retos con filtro opcional
@app.route("/retos", methods=["GET"])
def listar_retos():
    categoria = request.args.get("categoria")
    dificultad = request.args.get("dificultad")
    query = Reto.query
    if categoria:
        query = query.filter_by(categoria=categoria)
    if dificultad:
        query = query.filter_by(dificultad=dificultad)
    retos = query.all()
    return jsonify([{
        "id": r.id,
        "titulo": r.titulo,
        "descripcion": r.descripcion,
        "categoria": r.categoria,
        "dificultad": r.dificultad,
        "estado": r.estado
    } for r in retos])

# Crear reto
@app.route("/retos", methods=["POST"])
def crear_reto():
    data = request.get_json()
    nuevo = Reto(
        titulo=data["titulo"],
        descripcion=data["descripcion"],
        categoria=data["categoria"],
        dificultad=data["dificultad"],
        estado=data.get("estado", "pendiente")
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Reto creado con éxito"}), 201

# Actualizar reto
@app.route("/retos/<int:id>", methods=["PUT"])
def actualizar_reto(id):
    data = request.get_json()
    reto = Reto.query.get_or_404(id)
    reto.titulo = data.get("titulo", reto.titulo)
    reto.descripcion = data.get("descripcion", reto.descripcion)
    reto.categoria = data.get("categoria", reto.categoria)
    reto.dificultad = data.get("dificultad", reto.dificultad)
    reto.estado = data.get("estado", reto.estado)
    db.session.commit()
    return jsonify({"mensaje": "Reto actualizado con éxito"})

# Eliminar reto
@app.route("/retos/<int:id>", methods=["DELETE"])
def eliminar_reto(id):
    reto = Reto.query.get_or_404(id)
    db.session.delete(reto)
    db.session.commit()
    return jsonify({"mensaje": "Reto eliminado con éxito"})

if __name__ == "__main__":
    app.run(debug=True)
