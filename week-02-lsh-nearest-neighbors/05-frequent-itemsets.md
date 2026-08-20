# Frequent Itemsets

Goal:
find combinations of items that frequently occur together.

Example:
customers who buy bread may also buy milk.

## Support

```text
support(X) = transactions containing X
```

## Apriori principle

If an itemset is frequent, every subset must also be frequent.

This allows aggressive pruning.

## PCY idea

Hash item pairs into buckets to reduce candidate-pair memory.
