from datetime import datetime

from database.db import db


class Customer(db.Model):
    """
    Customer model.
    """

    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String, nullable=False)

    mobile = db.Column(db.String(10), nullable=False, unique=True)

    pan = db.Column(db.String(10), nullable=False)

    cibil_score = db.Column(db.Integer)

    score_fetched_at = db.Column(db.DateTime)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    credit_gaps = db.relationship(
        "CreditGap",
        backref="customer",
        cascade="all, delete-orphan",
        lazy=True
    )

    offers = db.relationship(
        "Offer",
        backref="customer",
        cascade="all, delete-orphan",
        lazy=True
    )

    def to_dict(self):
        """
        Serialize the customer model into a dictionary.
        """
        return {
            "id": self.id,
            "name": self.name,
            "mobile": self.mobile,
            "pan": self.pan,
            "cibil_score": self.cibil_score,
            "score_fetched_at": (
                self.score_fetched_at.isoformat()
                if self.score_fetched_at
                else None
            ),
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            ),
        }