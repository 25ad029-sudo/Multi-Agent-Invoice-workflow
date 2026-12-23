
import fitz
import re


class InvoiceReader:

    def extract_invoice(self, pdf_path):

        print("\n--- INVOICE READER STARTED ---")

        with fitz.open(pdf_path) as document:

            text = ""

            for page in document:
                text += page.get_text() + "\n"

        invoice_match = re.search(
            r"Invoice\s*(?:Number|No\.?)\s*[:#-]?\s*([A-Z0-9-]+)",
            text,
            re.IGNORECASE
        )

        quantity_match = re.search(
            r"(?:^|\n)Quantity\s*:\s*(?:\n\s*)*([0-9]+)(?=\s*(?:\n|$))",
            text,
            re.IGNORECASE
        )

        amount_match = re.search(
            r"(?:Total Amount|Grand Total|Total)\s*[:=-]?\s*(?:Rs\.?|INR|₹)?\s*([\d,]+(?:\.\d{1,2})?)",
            text,
            re.IGNORECASE
        )

        if not invoice_match or not quantity_match or not amount_match:

            raise ValueError(
                "Required invoice details could not be extracted. "
                "Please check the PDF format."
            )

        invoice = {
            "invoice_number": invoice_match.group(1),
            "quantity": int(quantity_match.group(1)),
            "amount": float(
                amount_match.group(1).replace(",", "")
            )
        }

        print("\nExtracted Invoice Details:")

        for key, value in invoice.items():
            print(key, ":", value)

        print("\n--- INVOICE READER COMPLETED ---")

        return invoice


if __name__ == "__main__":

    reader = InvoiceReader()

    pdf_path = input("Enter Invoice PDF path: ")

    try:

        invoice = reader.extract_invoice(pdf_path)

    except Exception as e:

        print("Error:", e)

