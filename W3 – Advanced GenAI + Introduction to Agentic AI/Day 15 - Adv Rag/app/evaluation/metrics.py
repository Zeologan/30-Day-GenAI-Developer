
def precision_at_k(retrieved_sources, expected_sources):

    if not retrieved_sources:
        return 0.0

    expected = set(expected_sources)

    relevant_count = sum(
        1
        for source in retrieved_sources
        if source in expected
    )

    return relevant_count / len(retrieved_sources)


def recall_at_k(retrieved_sources, expected_sources):

    if not expected_sources:
        return 0.0

    retrieved = set(retrieved_sources)

    expected = set(expected_sources)

    relevant_count = len(
        retrieved.intersection(expected)
    )

    return relevant_count / len(expected)


def reciprocal_rank(retrieved_sources, expected_sources):

    expected = set(expected_sources)

    for rank, source in enumerate(
        retrieved_sources,
        start=1
    ):

        if source in expected:
            return 1 / rank

    return 0.0


def calculate_average(results):

    metric_names = [
        "precision",
        "recall",
        "mrr",
        "groundedness",
        "relevance"
    ]

    summary = {}

    if not results:
        return summary

    for metric in metric_names:

        total = sum(
            result[metric]
            for result in results
        )

        average = total / len(results)

        summary[metric] = round(
            average,
            3
        )

    return summary
