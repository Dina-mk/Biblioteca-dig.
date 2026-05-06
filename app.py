from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libros.id'), primary_key=True),
    db.Column('genero_id', db.Integer, db.ForeignKey('generos.id'), primary_key=True)
)


class Autor(db.Model):
    __tablename__ = 'autores'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))
    
    libros = db.relationship('Libro', backref='autor', cascade="all, delete")


class Libro(db.Model):
    __tablename__ = 'libros'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer)
    
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'), nullable=False)
    
    generos = db.relationship('Genero', secondary=libro_genero, backref='libros')



class Genero(db.Model):
    __tablename__ = 'generos'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)



def init_db():
    db.create_all()
    print("Base de datos creada")

def insertar_datos():
    g1 = Genero(nombre="Tecnología")
    g2 = Genero(nombre="Ciencia")
    g3 = Genero(nombre="Historia")
    g4 = Genero(nombre="Ficción")

    a1 = Autor(nombre="Autor 1", nacionalidad="Bolivia")
    a2 = Autor(nombre="Autor 2", nacionalidad="Perú")
    a3 = Autor(nombre="Autor 3", nacionalidad="Argentina")

    l1 = Libro(titulo="Libro A", anio=2020, autor=a1)
    l2 = Libro(titulo="Libro B", anio=2021, autor=a1)
    l3 = Libro(titulo="Libro C", anio=2019, autor=a2)
    l4 = Libro(titulo="Libro D", anio=2018, autor=a3)
    l5 = Libro(titulo="Libro E", anio=2022, autor=a3)

    l1.generos = [g1, g2]
    l2.generos = [g2]
    l3.generos = [g3]
    l4.generos = [g4]
    l5.generos = [g1, g4]

    db.session.add_all([g1, g2, g3, g4, a1, a2, a3, l1, l2, l3, l4, l5])
    db.session.commit()

    print("Datos insertados")

def consultar_datos():
    autores = Autor.query.all()

    for autor in autores:
        print(f"\nAutor: {autor.nombre}")
        for libro in autor.libros:
            print(f"  Libro: {libro.titulo}")
            print("   Géneros:", [g.nombre for g in libro.generos])

def actualizar_datos():
    libro = Libro.query.first()
    if libro:
        libro.titulo = "Nuevo Título"
        db.session.commit()
        print("Libro actualizado")

def eliminar_datos():
    autor = Autor.query.first()
    if autor:
        db.session.delete(autor)
        db.session.commit()
        print("Autor eliminado con sus libros")

# =====================
# MAIN
# =====================
if __name__ == "__main__":
    with app.app_context():
        insertar_datos()