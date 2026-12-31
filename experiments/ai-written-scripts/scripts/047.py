# packages: pymupdf
# task: create a PDF and extract text and images
import pymupdf

doc = pymupdf.open()
for i in range(3):
    page = doc.new_page()
    page.insert_text((72, 72), f"Chapter {i + 1}", fontsize=24)
    page.insert_textbox(pymupdf.Rect(72, 100, 500, 300),
                        "This is sample body text with a keyword: invoice.", fontsize=12)
    page.draw_rect(pymupdf.Rect(72, 320, 250, 420), color=(1, 0, 0), fill=(0.9, 0.9, 1))
doc.set_toc([[1, f"Chapter {i + 1}", i + 1] for i in range(3)])
doc.set_metadata({"title": "Sample"})
doc.save("sample.pdf")
doc.close()

with pymupdf.open("sample.pdf") as pdf:
    print(pdf.page_count, pdf.metadata["title"], pdf.get_toc())
    for page in pdf:
        print(page.number, page.get_text().strip().replace("\n", " "))
        for rect in page.search_for("invoice"):
            page.add_highlight_annot(rect)
    pix = pdf[0].get_pixmap(dpi=100)
    pix.save("page1.png")
    print(pix.width, pix.height)
    blocks = pdf[0].get_text("blocks")
    print(len(blocks), "blocks")
    pdf.save("highlighted.pdf", garbage=3, deflate=True)

out = pymupdf.open()
with pymupdf.open("sample.pdf") as pdf:
    out.insert_pdf(pdf, from_page=0, to_page=1)
out.save("first_two.pdf")
print("pages in excerpt:", len(out))
