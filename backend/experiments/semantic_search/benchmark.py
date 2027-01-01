# This file conducts tests to find the optimal chunking algorithm for semantic search
# Results must be relevant and as computationally inexpensive as possible.

import json
from services.semantic_search import perform_search
from database import Database
from time import perf_counter

db = Database("experiments/semantic_search/overlapping.db")

# Loads test questions and converts to json
def load_test_questions(path: str):
    try:
        with open(path) as file:
            question_list = json.loads(file.read())
    except FileNotFoundError:
        raise FileNotFoundError('Error whilst finding question file')

    return question_list

test_questions = load_test_questions('experiments/semantic_search/questions.json')

evaluated_questions = []

for question in test_questions:
    start_timer = perf_counter()
    results = perform_search(db, question["query"])
    end_timer = perf_counter()

    total_time_to_search = end_timer - start_timer

    comparison_object = {
        "question_id": question["id"],
        "question": question["query"],
        "expected_content": question["expected_content"],
        "results": results,
        "time_seconds": total_time_to_search
    }

    print(f"{"*"*50}")
    print(f"Question No {question["id"]}/{len(test_questions)} \n")
    print(f"Question: {question["query"]} \n")
    print(f"Expected Answer: {question["expected_content"]} \n")

    for position, result in enumerate(results, start=1):
        print(f"Result {position} of {len(results)} \n")
        print(f"{result["text"]} \n")
        print(f"Similarity: {result['score']:.4f} \n")

        while True:
            try: 
                relevance_rating = int(input("Please enter a relevance rating (0-2): "))

                if relevance_rating in (0, 1, 2):
                    break

                print("Please enter a valid value between 0-2")

            except ValueError:
                print("Please enter a valid value")

        result["relevance_rating"] = relevance_rating

    evaluated_questions.append(comparison_object)

    with open("experiments/semantic_search/results/overlapping_chunking.json", "w") as file:
        json.dump(evaluated_questions, file, indent=4)