from ollama import chat

# Todo:
# turn summary into its own class similar to how it is done for flashcard

from models import FlashcardList

def create_flashcards(text, maximum_count):
    flashcard_prompt = """
    Generate revision flashcards from the academic material below.

    Identify the important concepts and create one flashcard per concept.

    Requirements:
    - Generate as many useful, distinct flashcards as possible,
    up to a maximum of {maximum_count}.
    - Generate fewer only if there are insufficient distinct concepts.
    - Keep questions focused and answers concise.
    - Prioritise mathematical and factual accuracy.
    - Base questions and answers on the supplied material.
    - Avoid duplicate questions and unnecessary detail.
    - Use LaTeX for mathematics ($...$ or $$...$$).

    Return only the requested structured output.

    Content:
    {text}
    """

    # Format allows responses to be structured
    response = chat(
        model='qwen3.5:4b',
        think=False,
        messages=[
            {
                'role': 'user',
                'content': flashcard_prompt.format(maximum_count=maximum_count, text=text)
            }
        ],
        format=FlashcardList.model_json_schema()
    )

    generated_flashcards = FlashcardList.model_validate_json(response.message.content)
    generated_flashcards.flashcards = generated_flashcards.flashcards[:maximum_count]

    return generated_flashcards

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