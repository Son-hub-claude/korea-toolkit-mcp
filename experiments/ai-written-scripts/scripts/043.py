# packages: pypdf reportlab
# task: merge, split, extract and encrypt PDFs
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def make_pdf(path, pages, label):
    c = canvas.Canvas(path, pagesize=A4)
    for i in range(pages):
        c.setFont("Helvetica", 18)
        c.drawString(72, 750, f"{label} page {i + 1}")
        c.showPage()
    c.save()


make_pdf("a.pdf", 3, "Alpha")
make_pdf("b.pdf", 2, "Beta")
make_pdf("stamp.pdf", 1, "          DRAFT")

writer = PdfWriter()
writer.append("a.pdf")
writer.append("b.pdf", pages=(0, 1))
stamp = PdfReader("stamp.pdf").pages[0]
for page in writer.pages:
    page.merge_page(stamp)
writer.pages[0].rotate(90)
writer.add_metadata({"/Title": "Merged", "/Author": "script"})
writer.write("merged.pdf")

reader = PdfReader("merged.pdf")
print("pages:", len(reader.pages), reader.metadata.title)
for page in reader.pages:
    print(page.extract_text().strip().replace("\n", " | "))

first = PdfWriter()
first.add_page(reader.pages[0])
first.encrypt("secret", algorithm="AES-256")
first.write("locked.pdf")

locked = PdfReader("locked.pdf")
print("encrypted:", locked.is_encrypted)
locked.decrypt("secret")
print(locked.pages[0].extract_text())
