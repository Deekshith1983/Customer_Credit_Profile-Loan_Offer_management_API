from datetime import datetime

from database.db import db


class CreditGap(db.Model):
    """
    Credit gap model.
    """

    __tablename__ = "credit_gaps"

    id = db.Column(db.Integer, primary_key=True)

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id"),
        nullable=False
    )

    factor = db.Column(
        db.String,
        nullable=False
    )

    current_value = db.Column(
        db.String,
        nullable=False
    )

    ideal_value = db.Column(
        db.String,
        nullable=False
    )

    impact = db.Column(
        db.String,
        nullable=False
    )

    estimated_score_gain = db.Column(
        db.Integer,
        nullable=False
    )

    action_description = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String,
        default="open"
    )

    resolved_at = db.Column(db.DateTime)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def to_dict(self):
        """
        Serialize the credit gap model into a dictionary.
        """
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "factor": self.factor,
            "current_value": self.current_value,
            "ideal_value": self.ideal_value,
            "impact": self.impact,
            "estimated_score_gain": self.estimated_score_gain,
            "action_description": self.action_description,
            "status": self.status,
            "resolved_at": (
                self.resolved_at.isoformat()
                if self.resolved_at
                else None
            ),
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            ),
        }