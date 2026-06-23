from sqlalchemy.exc import IntegrityError

from database.db import db
from models.customer import Customer


class CustomerRepository:

    @staticmethod
    def create(customer):
        try:
            db.session.add(customer)
            db.session.commit()
            return customer
        except IntegrityError:
            db.session.rollback()
            raise

    @staticmethod
    def get_by_id(customer_id):
        return db.session.get(Customer, customer_id)

    @staticmethod
    def get_by_mobile(mobile):
        return Customer.query.filter_by(
            mobile=mobile
        ).first()

    @staticmethod
    def update():
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

    @staticmethod
    def delete(customer):
        try:
            db.session.delete(customer)
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise