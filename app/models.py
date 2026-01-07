from db import db

class Bank(db.Model):
    __tablename__ = 'bank'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

class Branch(db.Model):
    __tablename__ = 'branch'

    ifsc = db.Column(db.String, primary_key=True)
    branch = db.Column(db.String)
    address = db.Column(db.String)
    city = db.Column(db.String)
    district = db.Column(db.String)
    state = db.Column(db.String)
    bank_id = db.Column(db.Integer, db.ForeignKey('bank.id'))
    bank = db.relationship('Bank', backref=db.backref('branches', lazy=True))
