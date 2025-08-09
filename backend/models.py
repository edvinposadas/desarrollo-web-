"""models.py - definición del modelo Reto"""
from database import db

class Reto(db.Model):
    __tablename__ = 'retos'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(255), nullable=False)
    descripcion = db.Column(db.String(500), nullable=False)
    categoria = db.Column(db.String(100), nullable=False)
    dificultad = db.Column(db.String(20), nullable=False)  # bajo/medio/alto
    estado = db.Column(db.String(20), nullable=False)      # pendiente/en proceso/completado
