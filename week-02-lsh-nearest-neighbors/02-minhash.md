# MinHash

MinHash produces compact signatures that approximate Jaccard similarity.

Key property:

```text
P[minhash(A) = minhash(B)] = Jaccard(A,B)
```

Rather than compare very large sets directly, compare their signatures.

Use cases:
- near-duplicate documents
- similar users
- similar products
- plagiarism detection
