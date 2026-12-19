import subprocess 
from pathlib import Path

def convert_to_pdf(original_path, output_directory):
    # Find the path of the would-be converted file
    original_file = Path(original_path)
    pdf_path = Path(output_directory) / f"{original_file.stem}.pdf"

    # Converts .docx .pptx to .pdf
    subprocess.run([
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        "--headless",
        "--convert-to", "pdf",
        "--outdir", output_directory,
        original_path
    ], check=True, timeout=60)

    # Ensures the file is there before returning path
    if not pdf_path.is_file():
        raise RuntimeError("Document conversion failed")

    return str(pdf_path)