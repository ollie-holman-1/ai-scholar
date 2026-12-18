# Considerations:

# notation issues:
# --> inverse superscript/subscript notation when multiple characters (e.g., x⁻¹ vs x⁻¹)
# --> exponents/subscripts that are not in the correct position (e.g., ex vs e^x)

# font size issues:
# --> when large titles present, text is being considered as super/subscript
# --> temporary solution has been to only consider characters where previos font sizes <= 13, indicating no title
# --> may fluctuate with different documents so will need to be adjusted somehow

# architecture:
# --> convert to object oriented programming

from pypdf import PdfReader
from ollama import chat
import json

# List of characters that require translation
SUPERSCRIPTS = str.maketrans("0123456789+-=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ")
SUBSCRIPTS = str.maketrans("0123456789+-=()nij", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₙᵢⱼ") 

# Creates summary of a document given a page number
def create_summary_of_document_page(text, word_count=100):

    # Basic prompt for speed, consider upgrading to more advanced model
    qwen_prompt = """
    Generate a concise revision summary of the supplied academic material in approximately {word_count} words. The summary should be clear, accurate, and suitable for revision purposes. Ensure that all mathematical expressions are preserved in LaTeX format.

    Sumarise Below:
    {text}
    """

    response = chat(
        model='qwen3.5:4b',
        think=False,
        messages=[
            {
                'role': 'user',
                'content': qwen_prompt.format(text=text, word_count=word_count)
            },
        ],
    )

    return response['message']['content']

# Update the summary of a speciifc page in documents JSON file
def update_document_summary(path, page_number, summary):
    with open(path, "r") as json_file:
        document_data = json.load(json_file)

    document_data["pages"][page_number - 1]["summary"] = summary

    with open(path, "w", encoding="utf-8") as json_file:
        json.dump(document_data, json_file, ensure_ascii=False, indent=4)

def convert_document_to_json(document_dict):
    file_name = document_dict["id"]
    document_to_json = json.dumps(document_dict, ensure_ascii=False, indent=4)
    with open(f"jsons/{file_name}.json", "w", encoding="utf-8") as json_file:
        json_file.write(f"{document_to_json}")

def extract_document(filepath, document_id, name):
    reader = PdfReader(filepath)
    document_length = len(reader.pages)

    document_dict = {"id": document_id, "name": name, "path": filepath, "page_count" : document_length, "file_type": "pdf", "pages": []}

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
