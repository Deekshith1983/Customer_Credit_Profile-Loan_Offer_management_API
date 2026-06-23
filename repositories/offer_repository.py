from database.db import db
from models.offer import Offer
from sqlalchemy import select

class OfferRepository:

    @staticmethod
    def create(offer):
        db.session.add(offer)
        db.session.commit()
        return offer

    @staticmethod
    def get_by_id(offer_id):
        return db.session.get(Offer, offer_id)

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def get_by_customer(customer_id):

        stmt = (
            select(Offer)
            .where(
                Offer.customer_id == customer_id
            )
        )

        return db.session.execute(
            stmt
        ).scalars().all()