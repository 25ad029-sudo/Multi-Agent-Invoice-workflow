

class ValidationAgent:

    def validate_invoice(self, invoice, purchase_order):

        print("\n--- VALIDATION AGENT STARTED ---")

        errors = []

        print("\n--- DEBUG DETAILS ---")

        print("Invoice Number:", invoice["invoice_number"])
        print("Invoice Quantity:", invoice["quantity"])
        print("PO Quantity:", purchase_order["quantity"])

        print("Invoice Amount:", invoice["amount"])
        print("PO Amount:", purchase_order["amount"])

        print("\n--- COMPARISON ---")

        if int(invoice["quantity"]) != int(purchase_order["quantity"]):
            errors.append("Quantity Mismatch")

        if round(float(invoice["amount"]), 2) != round(float(purchase_order["amount"]), 2):
            errors.append("Price Mismatch")

        status = "Valid" if len(errors) == 0 else "Discrepancy Found"

        result = {
            "invoice_number": invoice["invoice_number"],
            "po_number": purchase_order["po_number"],
            "invoice_quantity": invoice["quantity"],
            "po_quantity": purchase_order["quantity"],
            "invoice_amount": invoice["amount"],
            "po_amount": purchase_order["amount"],
            "errors": errors,
            "status": status
        }

        print("\n--- VALIDATION RESULT ---")

        print("Validation Status:", status)

        if len(errors) == 0:
            print("All invoice details match with Purchase Order.")
            print("Invoice is Valid.")

        else:
            for error in errors:
                print("-", error)

        print("\n--- VALIDATION AGENT COMPLETED ---")

        return result

