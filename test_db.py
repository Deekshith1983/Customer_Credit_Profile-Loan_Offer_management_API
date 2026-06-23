from app import create_app

from services.credit_gap_service import CreditGapService

app = create_app()

with app.app_context():

    gap = CreditGapService.create_credit_gap(
        1,
        {
            "factor": "Payment History",
            "current_value": "70%",
            "ideal_value": "100%",
            "impact": "high",
            "estimated_score_gain": 40,
            "action_description": "Pay EMIs on time"
        }
    )

    print(gap.id)