# Use Case: Recommendation Platform

User-item events:
click, view, buy, rate.

Pipeline:

```text
Events
  -> sparse interaction matrix
  -> similarity / matrix factorization
  -> candidate generation
  -> ranking
```

Large-scale design separates candidate generation from final ranking.
