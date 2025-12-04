from app import db

# Client model
class Client(db.Model):
    __tablename__ = 'clients'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200))
    project_name = db.Column(db.String(100))
    project_type = db.Column(db.String(50))
    documents = db.relationship('Document', backref='client', lazy=True)

# Project model
class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(200))

# Document model
class Document(db.Model):
    __tablename__ = 'documents'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    
    type = db.Column(db.String(50))  # invoice, quotation, taking-off
    file_path = db.Column(db.String(200))