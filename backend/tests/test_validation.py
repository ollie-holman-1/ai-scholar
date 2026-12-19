import asyncio
from fastapi import UploadFile
from services.validation import validate_file

async def main():
    with open("example.pptx", "rb") as f:
        file = UploadFile(
            file=f,
            filename="example.pptx"
        )

        result = await validate_file(file)
        print(result)

asyncio.run(main())