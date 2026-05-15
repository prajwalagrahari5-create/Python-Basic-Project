from PyPDF2 import PdfWriter

merger = PdfWriter()

pdfs = []
n = int(input("How many PDFs do you want to merge?\n"))

for i in range(n):
    name = input(f"Enter the name of PDF {i+1}: ")
    
    # Add .pdf if user forgot
    if not name.endswith(".pdf"):
        name += ".pdf"
        
    pdfs.append(name)

for pdf in pdfs:
    try:
        merger.append(pdf)
    except FileNotFoundError:
        print(f"File not found: {pdf}")

merger.write("merged-pdf.pdf")
merger.close()

print("PDFs merged successfully!")

