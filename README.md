# AI-Scholar

> **Scholar is currently in early development. Features, architecture and installation requirements are subject to change.**

## Overview

AI Scholar is a hobby open-source project that uses local AI models to create revision content from educational materials.

After uploading a document, the web application communicates with a local AI model to generate summaries.

As development continues, I plan on adding functionality to generate revision content (e.g flashcards), quizzes and mock exams under timed conditions and conversational-like tutoring (highlighting text and asking for clarification). Semantic search should also be added, where you can search for similar documents and summaries.

## Current Functionality

- Upload PDF documents for storage and viewing
- AI summaries produced by Qwen through Ollama per page, displayed in Markdown and Latex

## Technology Stack

- **React/Vite** for the front-end
- **Python with FastAPI** for the back-end
- **Qwen** run locally with ollama

## Current Limitations

- Speed of AI content generation with local models
- Mathematical accuracy of summaries
- Design (minor)

## Future Development

### Generation of content such as:

- Flashcards
- Quizzes
- Mock papers under exam conditions
- Conversational-like questioning that mimics a tutor
- 'Highlight to clarify'

### Architectural changes such as:

- AI content streaming for increased percieved speed
- Chunking to increase efficiency and accuracy of AI responses
- Semantic search to return all related content based on topics or keywords
- Potential integration with cloud-based models such as GPT, Claude, etc.

### Design changes such as:

- Overall colour-scheme and design

---

## Author

Developed by Ollie Holman.

[LinkedIn](https://www.linkedin.com/in/ollie-holman-81b728398/)