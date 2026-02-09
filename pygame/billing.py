import fitz  # PyMuPDF

# Path to the PDF file
pdf_path = "/mnt/data/Invoice_Of_Cool_Health_Spa_-_Boosting_2081[1].pdf"

# Open the PDF
doc = fitz.open(pdf_path)

# Extract text from each page
invoice_text = ""
for page in doc:
    invoice_text += page.get_text() + "\n"

doc.close()

# Print extracted text
print("Extracted Invoice Data:\n")
print(invoice_text)

# Process extracted text (Simple Parsing)
lines = invoice_text.split("\n")

# Extracting important details
invoice_details = {
    "Company": "Cool Health Spa",
    "Address": "Boudha, Kathmandu, Nepal",
    "Date": None,
    "Prepared By": None,
    "Bank Name": None,
    "Account Number": None,
    "Total Amount": None,
    "Amount in Words": None
}

for i, line in enumerate(lines):
    if "Date:" in line:
        invoice_details["Date"] = lines[i + 1].strip()
    if "Prepared By" in line:
        invoice_details["Prepared By"] = lines[i + 1].strip()
    if "Bank Name" in line:
        invoice_details["Bank Name"] = lines[i + 1].strip()
    if "Account No" in line:
        invoice_details["Account Number"] = lines[i + 1].strip()
    if "Grand Total" in line:
        invoice_details["Total Amount"] = lines[i + 1].strip()
    if "In Word" in line:
        invoice_details["Amount in Words"] = lines[i + 1].strip()

# Display extracted details
print("\nFormatted Invoice Details:")
for key, value in invoice_details.items():
    print(f"{key}: {value}")
