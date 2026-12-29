
<div align="center">

# AI Scholar

**AI Scholar (name to be decided) is a platform created to assist with my mathematics degree which utilises self-hosted models to generate summaries, Flashcards and tests of uploaded study documents.**

![React](https://img.shields.io/badge/React-20232A?style=flat&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat&logo=ollama&logoColor=white)

<img src="docs/screenshots/document-page-with-summary.png" alt="AI Scholar document interface" width="900">

</div>

## Overview

AI Sholar was created with students in mind. Using self-hosted AI models, it can generate summaries, provide clarifications, produce flashcards and tests based on documents that are uploaded. It was designed to assist with my learning throughout my undergraduate mathematics degree. As development proceeded, I realised that it can equally be used for most subjects across beginner/intermediate levels. 

Chatbots such as GPT, Claude and Gemini have limits, and subscription costs, and make it difficult to keep organised with lots of documents and content. AI Scholar solves this by utilising free, self-hosted models and providing built-in document organisation. Furthermore, potentially sensitive documents are kept on your computer only and no training occurs from their content when using locally hosted models.

## Motivation

I have been a hobbyist programmer my whole life but have never committed to building a project and maintaining it on GitHub. Doing so allows me to create a public record of its development and potentially be used by other people. 

Furthermore, I wanted to develop something from the ground up with MINIMAL use of AI. In this project, AI has been used to discuss architectural decisions, understand unfamiliar concepts and assist with some debugging. The majority of the functionality has been implemented myself.

As a student, I am provided a lot of material to supplement learning. The software on which it is provided is generally messy, disorganised and confusing. AI Scholar allows me to not only upload and organise this material, but also learn from it, in a way that suits me.

Through development I hope to learn about machine learning (when deciding what content I should be tested on), semantic search (by returning specific search results across all content) and AI development (specifically Ollama, prompting and structured responses). Prior to this project, I haven't implemented any of this functionality before.

## Features

### Document Management

Supports .pdf, .pptx and .docx
Can upload documents and view them in a dedicated viewing panel

<img src="docs/screenshots/documents-page.png" alt="Document management" width="900">

### AI-Powered Summarisation

Document summaries are displayed by feeding page content into a local Ollama model and prompted efficiently.

Summaries, as well as all other content, are displayed using Markdown and in LaTeX format which accurately display mathematical formulas.

<img src="docs/screenshots/document-page-with-summary.png" alt="Document summarisation" width="900">

### Highlight to Clarify

Any content can be highlighted in the document viewer and asked to be clarified. Clarifications are provided in real-time, with plans to turn this into a conversational AI tutor.

<img src="docs/screenshots/document-clarification.png" alt="Highlight to Clarify" width="900">

### Flashcard Generation and Management

Flashcards are currently generated from a page of a document. You can choose how many flashcards you want to be generated. Based on the content, the local model will then generate suitable questions and answers in flashcard format - of the requested quantity.

Flashcards belong in Decks which can be created and managed under the flashcard tab. Selecting a Deck opens the Study Deck, which displays all flashcards and allows you to 'revise'. You can edit and delete each flashcard, as well as 'Shuffle' the Deck to improve your understanding.

<table>
  <tr>
    <td align="center"><b>Flashcard generation</b></td>
    <td align="center"><b>Deck management</b></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/generate-flashcards.png" alt="Flashcard generation"></td>
    <td><img src="docs/screenshots/flashcard-page.png" alt="Flashcard management"></td>
  </tr>
</table>

### Flashcard Testing

Tests can be generated from either a selection of decks or all decks (by leaving the selection blank). You will be tested on random questions from the Deck selection, creating variation in the test sessions.

Even if connection is lost or page is closed, test progress is stored, meaning returning to the page resumes at the point you left.

<table>
  <tr>
    <td align="center"><b>Test configuration</b></td>
    <td align="center"><b>Testing interface</b></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/create-flashcard-test.png" alt="Test configuration"></td>
    <td><img src="docs/screenshots/flashcard-test.png" alt="Flashcard testing"></td>
  </tr>
</table>

### Performance Analysis

The result of each Flashcard and the time taken to recall its answer are recorded and stored to the database. I would like to use this data to develop an intelligent testing algorithm which selects Flashcards based on past performance. The aim is to prioritise questions with limited historical data, questions frequently answered incorrectly and questions that have not been recently attempted. AI Scholar should eventually provide a personalised revision strategy rather than rely on random selection.

These statistics are also used to display a nice results page at the end of each test. 

<img src="docs/screenshots/flashcard-test-results.png" alt="Flashcard test results" width="900">

## Technology Stack

| Area | Technologies |
| --- | --- |
| Frontend | React, TypeScript, CSS |
| Backend | Python, FastAPI |
| Database | SQLite |
| AI Inference | Ollama |
| Mathematical Rendering | KaTeX |
| Markdown Rendering | React Markdown |
| Icons | Lucide |

## Architecture

The frontend communicates with the backend via an API written in Python with FastAPI. Calls are made with fetch() commands within a custom API wrapper located in /api.

The backend communicates
1) with SQL via a Python sqlite3 database. Queries are written and executed in plain SQL.
2) with ollama via the official Ollama Python SDK

## Getting Started

### Development status

AI Scholar is currently being actively developed and is not yet ready for installation (although I do plan for this). Once ready, I will provide installation instructions, model requirements and general configuration details.

## Development Roadmap

### Implemented

- [x] Document uploading and viewing
- [x] AI-powered document summarisation
- [x] Highlight to Clarify
- [x] AI-powered Flashcard generation
- [x] Flashcard and Deck management
- [x] Flashcard testing
- [x] Persistent and resumable test sessions
- [x] Session performance statistics

### Planned

- [ ] Document chunking and vector embeddings
- [ ] Semantic search
- [ ] Context-aware AI tutor
- [ ] Historical test sessions
- [ ] Long-term performance analysis
- [ ] Adaptive Flashcard selection
- [ ] AI-generated mock examinations
- [ ] Dark mode
