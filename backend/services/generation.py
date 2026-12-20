from ollama import chat

from pydantic import BaseModel

# Todo:
# turn summary into its own class similar to how it is done for flashcard

class Flashcard(BaseModel):
    question: str
    answer: str

def create_flashcard(text):
    flashcard_prompt = """
    Generate an accurate flashcard from the content provided, including a question and an answer. Allow answers to be represented in latex where necessary.

    Content: {text}
    """

    # Format allows responses to be structured
    response = chat(
        model='qwen3.5:4b',
        think=False,
        messages=[
            {
                'role': 'user',
                'content': flashcard_prompt.format(text=text)
            }
        ],
        format=Flashcard.model_json_schema()
    )

    flashcard = Flashcard.model_validate_json(response.message.content)

    return flashcard

# Creates summary of a document given a page number
def create_summary_of_document_page(text, word_count=100):

    # Basic prompt for speed, consider upgrading to more advanced model
    summary_prompt = """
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
                'content': summary_prompt.format(text=text, word_count=word_count)
            },
        ],
    )

    return response['message']['content']