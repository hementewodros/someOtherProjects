from pypdf import PdfReader, PdfWriter, PageObject

def merge_pages(input_path, output_path):
    reader = PdfReader(input_path)
    writer = PdfWriter()

    total_pages = len(reader.pages)
    if total_pages <= 2:
        print("Not enough pages to merge after skipping first and last.")
        return

    # Define the A5 page size based on the first page
    a5_width = reader.pages[1].mediabox.width
    a5_height = reader.pages[1].mediabox.height

    a4_width = a5_width * 2
    a4_height = a5_height

    # Loop over all pages except first and last
    for i in range(1, total_pages - 1, 2):
        page = PageObject.create_blank_page(width=a4_width, height=a4_height)

        # Add left page
        page_left = reader.pages[i]
        page.merge_page(page_left)

        # Add right page if available
        if i + 1 < total_pages - 1:
            page_right = reader.pages[i + 1]
            page.merge_translated_page(page_right, a5_width, 0)

        writer.add_page(page)

    with open(output_path, "wb") as out_file:
        writer.write(out_file)

# Usage
merge_pages("input.pdf", "output-alphabet.pdf")
