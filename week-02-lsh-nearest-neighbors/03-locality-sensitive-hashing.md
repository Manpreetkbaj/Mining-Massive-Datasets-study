# Locality-Sensitive Hashing

LSH is designed so similar items are likely to collide in the same bucket.

Goal:
avoid O(n²) pairwise comparisons.

## Banding idea

Split a MinHash signature into bands.

Two items become candidate pairs if they agree in at least one band.

Probability curve:

```text
P(candidate) = 1 - (1 - s^r)^b
```

where:
- s = similarity
- r = rows per band
- b = number of bands

This produces an S-shaped threshold behavior.
