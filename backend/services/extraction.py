from pypdf import PdfReader

# List of characters that require translation
SUPERSCRIPTS = str.maketrans("0123456789+-=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ")
SUBSCRIPTS = str.maketrans("0123456789+-=()nij", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₙᵢⱼ") 

def extract_document(filepath, document_id, name, file_type):
    reader = PdfReader(filepath)
    document_length = len(reader.pages)

    document_dict = {"id": document_id, "name": name, "path": filepath, "page_count" : document_length, "file_type": file_type, "pages": []}

    for page_number, page in enumerate(reader.pages, start=1):
        page_data = {
            "page_number": page_number,
            "text": extract_page(page),
        }

        document_dict["pages"].append(page_data)

    return document_dict

# Extracts text from PDF page, applying translation where necessary
def extract_page(page):
    # Stores the previous sizes of fonts needed for sub/superscript conversion
    previous_font_size = None
    previous_y = None
    parts = []

    # Nested visitor function performs the translation whilst preserving previous font sizes/positions
    def visitor(text, cm, tm, font_dict, font_size):
        nonlocal previous_font_size, previous_y, parts

        y = tm[5]

        if not text.strip():
            parts.append(text)
        elif (
            previous_font_size is not None
            and previous_font_size <= 13
            and font_size <= 0.8 * previous_font_size
            and y > previous_y + 0.2 * previous_font_size
        ):
            parts.append(text.translate(SUPERSCRIPTS))
        elif (
            previous_font_size is not None
            and previous_font_size <= 13
            and font_size <= 0.8 * previous_font_size
            and y < previous_y + 0.2 * previous_font_size
        ):
            parts.append(text.translate(SUBSCRIPTS)
        )
        else:
            parts.append(text)
            previous_font_size, previous_y = font_size, y

        return parts;

    page.extract_text(visitor_text=visitor)

    return "".join(parts)