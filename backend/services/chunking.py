import hashlib
import pymupdf
import re

# Handles different chunking algorithms to split up files

# Default chunking option
def chunk_page(text: str, chunk_size: int = 200):
    # Returns a list of text split up by *chunk_size* words
    word_list = text.split(" ")
    chunk_list = []

    for i in range(0, len(word_list), chunk_size):
        words = word_list[i : i + chunk_size]
        chunk_list.append(" ".join(words))

    return chunk_list

# Contains a regexp of headings that we should identify to split chunks
HEADING = r"(?m)^(?=(?:Definition|Theorem|Lemma|Proposition)\s+\d)"

def chunk_by_heading(text: str) -> list[str]:
    chunks = []

    for section in re.split(HEADING, text):
        if section.strip():
            chunks.extend(chunk_page_overlap(section))

    return chunks

# Fixed chunking with a default 50 word overlap
def chunk_page_overlap(text: str, chunk_size: int = 200, overlap: int = 50):
    word_list = text.split(" ")
    chunk_list = []
    step_size = chunk_size - overlap

    for i in range(0, len(word_list), step_size):

        words = word_list[i : i + chunk_size]
        chunk_list.append(" ".join(words))

         # Stops if all words are covered to prevent incorrect chunking
        if i + chunk_size >= len(word_list):
            break
        
    return chunk_list


# Returns a hash for a given chunk
def hash_chunk(chunk: str):
    # Strings must be encoded before hashing 
    encoded_chunk = chunk.encode("utf-8")
    hash = hashlib.sha256(encoded_chunk)

    # Returns in a format suitable for sqlite3
    return hash.hexdigest()