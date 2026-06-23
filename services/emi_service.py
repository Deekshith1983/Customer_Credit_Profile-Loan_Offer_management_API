from math import pow


class EMIService:
    @staticmethod
    def calculate(principal, annual_interest_rate, tenure_months):
        """
        Calculate EMI using the standard reducing balance formula.

        EMI = [P × r × (1+r)^n] / [(1+r)^n − 1]

        where:
            P = Principal
            r = Monthly interest rate
            n = Number of months
        """

        r = annual_interest_rate / 12 / 100
        n = tenure_months

        if r == 0:
            return round(principal / n, 2)

        emi = (
            principal
            * r
            * pow((1 + r), n)
        ) / (
            pow((1 + r), n) - 1
        )

        return round(emi, 2)