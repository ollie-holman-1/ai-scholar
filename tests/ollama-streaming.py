# A test file to see how streaming works when generating AI content 

from ollama import chat
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import anyio

app = FastAPI()

@app.get('/test-ai-stream')
def test_ai_stream():
    return StreamingResponse(generate_stream_response())


async def generate_stream_response():
    test_prompt = "Please descibe equivalence models in 100 words"

    stream = chat(
        model='qwen3.5:4b',
        think=False,
        messages=[
            {
                'role': 'user',
                'content': test_prompt
            }
        ],
        stream=True
    )


    for chunk in stream:
        # print(chunk['message']['content'], end='', flush=True)

        yield chunk['message']['content']
        await anyio.sleep(0)