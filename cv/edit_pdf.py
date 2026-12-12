import fitz

# Open the PDF
doc = fitz.open("Teta-Christa-CV.pdf")

# Word you want to delete
word_to_delete = "2007"

# Go through every page
for page in doc:
    areas = page.search_for(word_to_delete)

    for area in areas:
        page.add_redact_annot(area, fill=(1, 1, 1))

    page.apply_redactions()

# Save the edited PDF
doc.save("edited_Teta-Christa-CV.pdf")

print("Words deleted successfully!")