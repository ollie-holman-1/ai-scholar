from fastapi import UploadFile
import zipfile

async def validate_file(file: UploadFile) -> str | None:
    if not file.filename: return None

    permitted_file_types = ['pdf', 'pptx', 'docx']
    file_extension = file.filename.split(".")[-1].lower()

    # Generic File Check
    if file_extension not in permitted_file_types: return None

    # Checks file_header to determine if PDF
    if file_extension == 'pdf':
        file_header = await file.read(5)
        await file.seek(0)

        if file_header != b"%PDF-":
            return None

        return 'pdf'

    # Determines .pptx or .docx based on structure of zip files
    if file_extension in ('pptx', 'docx'):
        print("PPTX or DOCX detected")
        try:
            with zipfile.ZipFile(file.file, "r") as archive:
                if file_extension == "pptx" and "ppt/presentation.xml" in archive.namelist():
                    return 'pptx'
                if file_extension == "docx" and "word/document.xml" in archive.namelist():
                    return 'docx'
        except zipfile.BadZipFile as e:
             print(f"File entered is not a valid .pptx or .docx")
             return None
        finally:
             await file.seek(0)

    return None

        



