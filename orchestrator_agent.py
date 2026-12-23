
import json

from invoice_reader import InvoiceReader
from validation_agent import ValidationAgent
from investigation_agent import InvestigationAgent
from resolution_agent import ResolutionAgent


class OrchestratorAgent:

    def load_purchase_order(self, po_number):

        with open("purchase_orders.json", "r") as file:
            purchase_orders = json.load(file)

        if po_number not in purchase_orders:
            raise ValueError("Purchase Order not found")

        return purchase_orders[po_number]

    def run_workflow(self, pdf_path, purchase_order):

        print("\n================================")
        print(" MULTI-AGENT INVOICE WORKFLOW")
        print("================================")

        print("\nStep 1: Invoice Reader")

        reader = InvoiceReader()
        invoice = reader.extract_invoice(pdf_path)

        print("\nStep 2: Validation Agent")

        validation = ValidationAgent()

        validation_result = validation.validate_invoice(
            invoice, purchase_order
        )

        print("\nStep 3: Investigation Agent")

        investigation = InvestigationAgent()

        investigation_report = investigation.investigate(
            invoice, purchase_order
        )

        print("\nStep 4: Resolution Agent")

        resolution = ResolutionAgent()

        resolution_result = resolution.resolve(
            investigation_report
        )

        final_result = {
            "invoice": invoice,
            "validation": validation_result,
            "investigation": investigation_report,
            "resolution": resolution_result
        }

        print("\n================================")
        print(" WORKFLOW COMPLETED")
        print("================================")

        return final_result


if __name__ == "__main__":

    agent = OrchestratorAgent()

    pdf_path = input("Enter Invoice PDF path: ")
    po_number = input("Enter Purchase Order Number: ")

    try:
        purchase_order = agent.load_purchase_order(po_number)

        result = agent.run_workflow(pdf_path, purchase_order)

        print("\nFinal Result:")
        print(result)

    except Exception as e:
        print("\nWorkflow Error:", e)
