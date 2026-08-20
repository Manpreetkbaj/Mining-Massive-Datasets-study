from collections import defaultdict

def pagerank(graph, damping=0.85, iterations=20):
    nodes = list(graph)
    n = len(nodes)
    rank = {node: 1.0 / n for node in nodes}

    for _ in range(iterations):
        next_rank = {node: (1 - damping) / n for node in nodes}

        dangling = sum(rank[node] for node in nodes if not graph[node])
        dangling_share = damping * dangling / n

        for node in nodes:
            next_rank[node] += dangling_share

        for src, links in graph.items():
            if not links:
                continue
            contribution = damping * rank[src] / len(links)
            for dst in links:
                next_rank[dst] += contribution

        rank = next_rank

    return rank
