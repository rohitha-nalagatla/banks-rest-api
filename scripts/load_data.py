import os
import sys

# Ensure project root is on sys.path so `import app` works when running this file directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import csv

from app import create_app, db
from app.models import Bank, Branch

app = create_app()

with app.app_context():
    banks_seen = {}
    # Load data from CSV
    with open('scripts/bank_branches.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        # Iterate through each row in the CSV
        for row in reader:
            bank_id = int(row['bank_id'])
            bank_name = row['bank_name']

            # Insert bank only once
            if bank_id not in banks_seen:
                bank = Bank(id=bank_id, name=bank_name)
                db.session.add(bank)
                banks_seen[bank_id] = True

            branch = Branch(
                ifsc=row['ifsc'],
                bank_id=bank_id,
                branch=row['branch'],
                address=row['address'],
                city=row['city'],
                district=row['district'],
                state=row['state']
            )
            db.session.add(branch)

    db.session.commit()
    print("Data loaded successfully")
