import math
import random

def distance(a, b):
    return math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))

def mean(points):
    return [
        sum(values) / len(points)
        for values in zip(*points)
    ]

def kmeans(points, k, iterations=20):
    centroids = random.sample(points, k)

    for _ in range(iterations):
        clusters = [[] for _ in range(k)]

        for p in points:
            idx = min(
                range(k),
                key=lambda i: distance(p, centroids[i])
            )
            clusters[idx].append(p)

        centroids = [
            mean(cluster) if cluster else centroids[i]
            for i, cluster in enumerate(clusters)
        ]

    return centroids
