import pytest
from flask import Flask
import os
import sys

# Ensure project root is on sys.path so `import app` works when running this file directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from db import db
from app.routes import api


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    app.register_blueprint(api, url_prefix='/api')

    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def sample_data(app):
    from app.models import Bank, Branch
    b = Bank(name='Test Bank')
    db.session.add(b)
    db.session.commit()
    br = Branch(ifsc='TEST0001', branch='Main', city='Town', state='State', bank_id=b.id)
    db.session.add(br)
    db.session.commit()
    return {'bank': b, 'branch': br}
