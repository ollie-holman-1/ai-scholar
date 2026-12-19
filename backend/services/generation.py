from ollama import chat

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