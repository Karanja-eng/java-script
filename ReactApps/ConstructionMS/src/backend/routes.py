from flask import request, jsonify, send_file
from app import app, db
from models import Client, Project, Document
from utils import generate_invoice, generate_quotation, generate_taking_off
import os
import logging
logger = logging.getLogger(__name__)

# Project routes
@app.route('/api/projects', methods=['GET'])
def get_projects():
    logger.debug("Handling GET /api/projects")
    projects = Project.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'description': p.description,
        'imageUrl': p.image_url
    } for p in projects])

@app.route('/api/projects/<int:project_id>/image', methods=['POST'])
def upload_project_image(project_id):
    logger.debug("Handling POST /api/projects/{project_id}/image")

    project = Project.query.get_or_404(project_id)
    file = request.files['image']
    file_path = os.path.join('uploads', f'project_{project_id}_{file.filename}')
    file.save(file_path)
    project.image_url = file_path
    db.session.commit()
    return jsonify({'message': 'Image uploaded'})

# Client routes
@app.route('/api/clients', methods=['GET', 'POST'])
def clients():
    if request.method == 'GET':
        logger.debug("Handling GET /api/clients")
        try:
            clients = Client.query.all()
            logger.debug("Fetched {len(clients)} clients")
            return jsonify([{
                'id': c.id,
                'name': c.name,
                'projectName': c.project_name,
                'address': c.address,
                'projectType': c.project_type
            } for c in clients])
        except Exception as e :
            logger.error(f"Error fetching clients: {str(e)}")
            return jsonify({'error': 'Failled to fetch Clients'}), 500
    elif request.method == 'POST':
        data = request.json
        logger.debug("Handling Post /api/clients with data: {data}")
        try:
            client = Client(
                name=data['name'],
                address=data['address'],
                project_name=data['projectName'],
                project_type=data['projectType']
            )
            db.session.add(client)
            db.session.commit()
            logger.debug(f"Client added with ID: {client.id}")
            return jsonify({'id': client.id})
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error adding client: {str(e)}")
            return jsonify({'error': 'Failed to add client'}), 500

      

@app.route('/api/clients/<int:client_id>', methods=['GET'])
def get_client(client_id):
    logger.debug("Handling GET /api/client{client_id}")
    try:
        client = Client.query.get_or_404(client_id)
        documents = Document.query.filter_by(client_id=client_id).all()
        return jsonify({
            'id': client.id,
            'name': client.name,
            'address': client.address,
            'projectName': client.project_name,
            'projectType': client.project_type,
            'documents': [{'id': d.id, 'type': d.type, 'filePath': d.file_path} for d in documents]
        })
    except Exception as e:
        logger.error(f"Error fetching client {client_id} {str(e)}")
        return jsonify({'error': 'Failed to fetch client'}), 500

# Booking route
@app.route('/api/booking', methods=['POST'])
def booking():
    data = request.json
    # In a real system, save inquiry to database or send email
    logger.debug("Handling POST /api/nooking with data: {data}")

    return jsonify({'message': 'Inquiry received'})

# Document generation routes
@app.route('/api/documents/invoice', methods=['POST'])
def create_invoice():
    data = request.json
    logger.dbug(f'Handling POST /api/documents/invoice with data: {data}')
    try:
        data = request.json
        client = Client.query.get_or_404(data['clientId'])
        file_path = generate_invoice(client, data['items'])
        document = Document(client_id=client.id, type='invoice', file_path=file_path)
        db.session.add(document)
        db.session.commit()
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        logger.error(f"Error generating Invoice {str(e)}")
        return jsonify({'error': 'Failed to generate Invoice '}), 500
@app.route('/api/documents/quotation', methods=['POST'])
def create_quotation():
    data = request.json
    logger.dbug(f'Handling POST /api/documents/quaotation with data: {data}')
    try:
        client = Client.query.get_or_404(data['clientId'])
        file_path = generate_quotation(client, data['items'])
        document = Document(client_id=client.id, type='quotation', file_path=file_path)
        db.session.add(document)
        db.session.commit()
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        logger.error(f"Error generating quotation {str(e)}")
        return jsonify({'error': 'Failed to generate quotation '}), 500

@app.route('/api/documents/taking-off', methods=['POST'])
def create_taking_off():
    data = request.json
    logger.dbug(f'Handling POST /api/documents/taking-off with data: {data}')
    try:
        client = Client.query.get_or_404(data['clientId'])
        file_path = generate_taking_off(client, data['items'])
        document = Document(client_id=client.id, type='taking-off', file_path=file_path)
        db.session.add(document)
        db.session.commit()
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        logger.error(f"Error generating taking_off sheet:  {str(e)}")
        return jsonify({'error': 'Failed to generate taking-off sheet '}), 500
