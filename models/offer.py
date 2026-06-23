from datetime import datetime

from database.db import db


class Offer(db.Model):
    """
    Offer model.
    """

    __tablename__ = "offers"

    id = db.Column(db.Integer, primary_key=True)

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id"),
        nullable=False
    )

    lender = db.Column(
        db.String,
        nullable=False
    )

    amount = db.Column(
        db.Float,
        nullable=False
    )

    interest_rate = db.Column(
        db.Float,
        nullable=False
    )

    tenure_months = db.Column(
        db.Integer,
        nullable=False
    )

    min_score_required = db.Column(
        db.Integer,
        default=650
    )

    status = db.Column(
        db.String,
        default="pending"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def to_dict(self):
        """
        Serialize the offer model into a dictionary.
        """
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "lender": self.lender,
            "amount": self.amount,
            "interest_rate": self.interest_rate,
            "tenure_months": self.tenure_months,
            "min_score_required": self.min_score_required,
            "status": self.status,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            ),
        }