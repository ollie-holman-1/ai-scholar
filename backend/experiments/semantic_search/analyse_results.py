import json
from statistics import mean

def analyse_results(path: str, top_k: int = 5):
    with open(path) as file:
        questions = json.load(file)

    precisions = []
    hits = []
    reciprocal_ranks = []
    search_times = []

    for question in questions:
        results = question["results"][:top_k]

        relevant_count = 0
        first_relevant_rank = None

        for rank, result in enumerate(results, start=1):
            if result["relevance_rating"] == 2:
                relevant_count += 1

                if first_relevant_rank is None:
                    first_relevant_rank = rank

        # Precision@k
        precisions.append(relevant_count / top_k)

        # Hit Rate@k
        hits.append(1 if relevant_count > 0 else 0)

        # Reciprocal Rank
        reciprocal_ranks.append(
            1 / first_relevant_rank if first_relevant_rank else 0
        )

        search_times.append(question["time_seconds"])

    return {
        "questions_evaluated": len(questions),
        "precision_at_k": mean(precisions),
        "hit_rate_at_k": mean(hits),
        "mrr": mean(reciprocal_ranks),
        "average_search_time_ms": mean(search_times) * 1000
    }


metrics = analyse_results(
    "experiments/semantic_search/results/overlapping_chunking.json"
)

print("\n--- BENCHMARK RESULTS ---\n")

print(f"Questions evaluated: {metrics['questions_evaluated']}")
print(f"Precision@5: {metrics['precision_at_k']:.2%}")
print(f"Hit Rate@5: {metrics['hit_rate_at_k']:.2%}")
print(f"MRR: {metrics['mrr']:.4f}")
print(f"Average search time: {metrics['average_search_time_ms']:.2f}ms")

with open(
    "experiments/semantic_search/results/fixed_chunking_metrics.json",
    "w"
) as file:
    json.dump(metrics, file, indent=4)