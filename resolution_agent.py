
class ResolutionAgent:

    def resolve(self, report):

        print("\n--- RESOLUTION AGENT STARTED ---")

        quantity_difference = report["quantity_difference"]
        amount_difference = report["amount_difference"]

        if quantity_difference == 0 and amount_difference == 0:

            decision = "Invoice is valid."
            action = "Recommend approval."
            status = "Approved"

        elif abs(amount_difference) <= 100 and quantity_difference == 0:

            decision = "Minor amount difference."
            action = "Check auto-approval eligibility."
            status = "Review Required"

        elif quantity_difference != 0:

            decision = "Quantity mismatch detected."
            action = "Prepare vendor clarification."
            status = "Pending Clarification"

        else:

            decision = "Major price mismatch."
            action = "Send for human approval."
            status = "Human Approval Required"

        result = {
            "decision": decision,
            "action": action,
            "status": status
        }

        print("Decision:", decision)
        print("Action:", action)
        print("Status:", status)

        return result
