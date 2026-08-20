# Use Case: Web / Document Deduplication

Problem:
billions of documents; pairwise comparison impossible.

Approach:
1. convert documents into shingles
2. compute MinHash signatures
3. apply LSH
4. generate candidate pairs
5. run exact similarity only on candidates

This converts an O(n²) comparison problem into a much smaller candidate-search problem.
