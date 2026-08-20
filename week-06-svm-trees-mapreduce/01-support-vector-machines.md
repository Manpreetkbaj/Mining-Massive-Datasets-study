# Support Vector Machines

SVM finds a separating hyperplane that maximizes margin.

For a linear classifier:

```text
w · x + b = 0
```

Support vectors are the points closest to the boundary.

Advantages:
- strong linear classifier
- works well with high-dimensional sparse data

Large-scale challenge:
training can be expensive without distributed/online formulations.
