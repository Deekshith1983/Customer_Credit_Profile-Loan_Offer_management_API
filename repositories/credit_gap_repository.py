from database.db import db
from models.credit_gap import CreditGap


class CreditGapRepository:

    @staticmethod
    def create(gap):
        db.session.add(gap)
        db.session.commit()
        return gap

    @staticmethod
    def get_by_id(gap_id):
        return db.session.get(CreditGap, gap_id)

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def get_by_customer(customer_id):
        return CreditGap.query.filter_by(
            customer_id=customer_id
        ).all()

    @staticmethod
    def get_open(customer_id):
        return CreditGap.query.filter_by(
            customer_id=customer_id,
            status="open"
        ).all()

    @staticmethod
    def get_resolved(customer_id):
        return CreditGap.query.filter_by(
            customer_id=customer_id,
            status="resolved"
        ).all()