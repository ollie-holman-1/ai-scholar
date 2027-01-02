# In this file, I began to look at structured chunking methods with PyMuPDF
# I realised that it is out of scope for at least v1 of scholar, therefore this file isn't used.

import pymupdf
from collections import Counter
import re

# Formats spans (PyMuPDFs text objects) into sub/superscript
# Wraps <sub> <sup> depending on font size differentiation
def format_math_spans(spans: list[dict]) -> str:
    if not spans: return ""

    # Find the most common font (establish this as baseline for comparison)
    list_of_fonts = [round(span["size"], 2) for span in spans]

    font_counts = Counter(list_of_fonts)

    baseline_font = font_counts.most_common(1)[0][0]

    # Find the most common y_position (establish this as baseline for comparison)
    y_positions = []

    for span in spans:
        rounded_font_size = round(span["size"], 2)

        if (rounded_font_size == baseline_font):
            y_positions.append(round(span["origin"][1], 2))

    y_position_counts = Counter(y_positions)

    baseline_y_position = y_position_counts.most_common(1)[0][0]

    formatted_text = ""

    # Arbitrary thresholds for comparison
    size_threshold = 0.85
    displacement_threshold = baseline_font * 0.05

    # For each span, compare text sizes and positions
    for span in spans:
        # Calculates the relative sizes/displacements
        relative_size = span["size"] / baseline_font
        displacement = span["origin"][1] - baseline_y_position

        if relative_size < size_threshold and displacement > displacement_threshold:
            # subcript
            formatted_text += f"<sub>{span["text"]}</sub>"
        elif relative_size < size_threshold and displacement < -displacement_threshold:
            # superscript
            formatted_text += f"<sup>{span["text"]}</sup>"
        else:
            # normal
            formatted_text += span["text"]

    return formatted_text

# Gets the figures and converts them to mathematical notation using format_math_spans
def recover_figure_text(doc, fig) -> str:
    page = doc[fig.page - 1]

    data = page.get_text("dict", clip=pymupdf.Rect(fig.bbox))

    constructed_text = ""

    for block in data["blocks"]:
        if block["type"] == 0:
            for line in block["lines"]:
                constructed_text += format_math_spans(line["spans"]) + "\n"

    return constructed_text.strip()

# Temporary pdf path parameter for testing
def generate_chunks(pdf_path):
    with pymupdf.open(pdf_path) as doc:

        cd = doc.to_chunks()

        recovered_figures = {}
        processed_chunks = []

        for fig in cd.figures:
            recovered_figures[fig.id] = recover_figure_text(doc, fig)

        for chunk in cd:
            corrected_text = chunk.text

            for figure_id in chunk.metadata.figure_ids:
                recovered_text = recovered_figures.get(figure_id)

                if not recovered_text or not recovered_text.strip():
                    continue

                regex_pattern = rf"\[Figure { re.escape(figure_id)}:[^\]]*\]"

                corrected_text = re.sub(
                    regex_pattern,
                    lambda match: recovered_text,
                    corrected_text
                )

            processed_chunks.append({
                "text": corrected_text,
                "section_path": chunk.metadata.section_path,
                "page_start": chunk.metadata.page_start,
                "page_end": chunk.metadata.page_end,
                "types": chunk.metadata.types,
                "bboxes": chunk.metadata.bboxes
            })

        return processed_chunks

def prepare_embedding_text(chunk: dict) -> str:
    chunk_section = " > ".join(chunk["section_path"])
    chunk_text = chunk["text"]  

    return f"Section: {chunk_section}\n\nContent:\n{chunk_text}"