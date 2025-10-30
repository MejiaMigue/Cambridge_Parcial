from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Area(db.Model):
    __tablename__ = 'areas'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    oficinas = db.relationship('Oficina', backref='area', lazy=True)
    empleados = db.relationship('Empleado', backref='area', lazy=True)

class Oficina(db.Model):
    __tablename__ = 'oficinas'
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), nullable=False, unique=True)
    area_id = db.Column(db.Integer, db.ForeignKey('areas.id'), nullable=False)
    empleados = db.relationship('Empleado', backref='oficina', lazy=True)

class Empleado(db.Model):
    __tablename__ = 'empleados'
    id = db.Column(db.Integer, primary_key=True)
    documento_identificacion = db.Column(db.String(20), unique=True, nullable=False)
    tipo_empleado = db.Column(db.String(20), nullable=False)
    tipo_profesor = db.Column(db.String(20), nullable=True)
    area_id = db.Column(db.Integer, db.ForeignKey('areas.id'), nullable=False)
    oficina_id = db.Column(db.Integer, db.ForeignKey('oficinas.id'), nullable=False)
