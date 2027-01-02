from ollama import chat, embed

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

# Generates a clarification of highlighted text given page context
def create_clarification_of_text(page_content: str, highlighted_text: str):
    clarification_prompt = """
    Context: {page_content}

    - Explain the selected text in the context of the supplied page.
    - Focus specifically on the highlighted concept.
    - Aim for 100–150 words.
    - Use a simple example where it aids understanding.
    - Avoid unnecessary introductions, repetition and summaries.
    - Use Markdown and LaTeX where appropriate.
    - Prioritise mathematical accuracy.

    Given the context provided, please clarify the following highlighted text in around 100-150 words: {highlighted_text}
    """

    clarification_stream_response = chat(
        model='qwen3.5:4b',
        think=False,
        messages=[
            {
                'role': 'user',
                'content': clarification_prompt.format(page_content=page_content, highlighted_text=highlighted_text)
            }
        ],
        stream=True
    )

    for chunk in clarification_stream_response:
        yield chunk['message']['content']

# Generates an embedding for a given string
# Default model is 'embeddinggemma'
# Returns normalised vectors, so cosine similarity is reduced to:
# similarity = vi · q
# Where q = search vector, vi = returned chunk vector
def generate_embedding(text: str, model: str = 'embeddinggemma') -> list[float]:
    embedding_response = embed(
        model = model,
        input = text,
    )

    return embedding_response['embeddings'][0]

# Embedding Gemma formats for embedding context:
# Documents
def format_document(text: str, title: str = "none") -> str:
    return f"title: {title} | text: {text}"

# Queries
def format_query(query: str, task: str = "search result") -> str:
    return f"task: {task} | query: {query}"