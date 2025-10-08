def page_rank(graph, damping=0.85, max_iterations=100, tol=1.0e-6):
    N = len(graph)
    ranks = {page: 1.0 / N for page in graph}  # initialize ranks equally

    for iteration in range(max_iterations):
        new_ranks = {}
        for page in graph:
            new_rank = (1 - damping) / N

            for node in graph:
                if page in graph[node]:  # if node links to this page
                    new_rank += damping * (ranks[node] / len(graph[node]))

            new_ranks[page] = new_rank

        diff = sum(abs(new_ranks[p] - ranks[p]) for p in graph)
        ranks = new_ranks
        if diff < tol:
            break

    return ranks
graph = {
    "A": ["B", "C"],
    "B": ["C"],
    "C": ["A"],
    "D": ["C"]
}
ranks = page_rank(graph)
print("Final PageRank Scores:")
for page, score in ranks.items():
    print(f"{page}: {score:.4f}")
