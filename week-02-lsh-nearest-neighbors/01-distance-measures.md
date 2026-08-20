# Distance Measures

Different data types require different similarity functions.

## Euclidean Distance

```text
sqrt(Σ(x_i - y_i)^2)
```

Useful for geometric numeric data.

## Manhattan Distance

```text
Σ |x_i - y_i|
```

## Cosine Similarity

```text
(x · y) / (||x|| ||y||)
```

Useful for sparse text vectors.

## Jaccard Similarity

```text
|A ∩ B| / |A ∪ B|
```

Useful for sets.

Choosing the wrong distance measure can make even a sophisticated algorithm ineffective.
