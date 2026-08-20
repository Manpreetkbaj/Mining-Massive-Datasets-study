# PageRank

PageRank models the importance of a node based on links from other important nodes.

For page i:

```text
PR(i) = (1-d)/N + d * Σ PR(j)/out_degree(j)
```

where:
- d = damping factor, often about 0.85
- N = number of pages
- j links to i

## Random-surfer interpretation

A user:
- follows a link with probability d
- jumps randomly with probability 1-d

## Iterative algorithm

1. Initialize each page with 1/N.
2. Distribute rank through outgoing links.
3. Add random-jump probability.
4. Repeat until convergence.

## Scale challenge

The Web graph is enormous and sparse, so adjacency-list processing is preferred over a dense matrix representation.
