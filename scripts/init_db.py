import os
import sys

# Ensure project root is on sys.path so `import app` works when running this file directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models import Bank, Branch

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    print("Tables created successfully")
