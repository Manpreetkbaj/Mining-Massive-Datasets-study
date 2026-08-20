# K-Means

Algorithm:

1. Choose k centroids.
2. Assign each point to nearest centroid.
3. Recompute centroid.
4. Repeat.

Objective:
minimize within-cluster squared distance.

MapReduce formulation:
- map point -> nearest cluster
- reduce cluster -> recompute centroid
