from flask import Flask, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
app = Flask(__name__)
logger.debug('Initializing Flask App')
CORS(app, resources={r"/api/*":{"origins": "http://localhost:3000"}})
logger.debug("CORS configured for http://localhost:3000")

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mssql+pyodbc://KARANJA-PC\\SQLEXPRESS/ConstructionManager''?driver=ODBC+Driver+17+for+SQL+Server''&trusted_connection=yes'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


try:
    db = SQLAlchemy(app)
    logger.debug('Database initialized successfully')
except Exception as e:
    logger.error(f"Failed to initialise database: {str(e)}")
    raise

# Import routes
from routes import *

if __name__ == '__main__':
    app.run(debug=True)