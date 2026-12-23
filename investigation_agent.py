
class InvestigationAgent:

    def investigate(self, invoice, purchase_order):

        print("\n--- INVESTIGATION AGENT STARTED ---")

        quantity_difference = (
            invoice["quantity"] - purchase_order["quantity"]
        )

        amount_difference = (
            invoice["amount"] - purchase_order["amount"]
        )

        if quantity_difference > 0:
            quantity_finding = "Invoice contains extra quantity."
        elif quantity_difference < 0:
            quantity_finding = "Invoice contains less quantity."
        else:
            quantity_finding = "Quantity matches."

        if amount_difference > 0:
            amount_finding = "Invoice amount is higher than PO."
        elif amount_difference < 0:
            amount_finding = "Invoice amount is lower than PO."
        else:
            amount_finding = "Amount matches."

        report = {
            "quantity_difference": quantity_difference,
            "amount_difference": amount_difference,
            "quantity_finding": quantity_finding,
            "amount_finding": amount_finding
        }

        print("Investigation Report:", report)

        return report
