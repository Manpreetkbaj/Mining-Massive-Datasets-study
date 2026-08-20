# Mining Massive Datasets Interview Cheat Sheet

| Problem | Algorithm / idea |
|---|---|
| distributed aggregation | MapReduce |
| Web importance | PageRank |
| near-duplicate sets | MinHash |
| avoid pairwise similarity | LSH |
| exact set similarity | Jaccard |
| sparse text similarity | Cosine |
| frequent baskets | Apriori / PCY |
| stream membership | Bloom Filter |
| stream distinct count | FM / HyperLogLog ideas |
| uniform stream sample | Reservoir Sampling |
| large graph importance | PageRank / centrality |
| recommendations | collaborative filtering |
| sparse matrix compression | SVD / matrix factorization |
| clustering | k-means |
| linear classification | SVM |
| interpretable nonlinear model | Decision Tree |

## Massive-data thinking

When asked to scale an algorithm, discuss:

1. data size
2. number of passes
3. communication cost
4. memory per worker
5. skew
6. partitioning
7. approximation
8. probabilistic summaries
9. fault tolerance
10. incremental computation
