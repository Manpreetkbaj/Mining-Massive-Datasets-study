# PageRank with MapReduce

For each node:
- emit its graph structure
- emit rank contribution to each outgoing neighbor

Reducer:
- reconstruct node
- sum incoming rank contributions
- apply damping

Multiple MapReduce rounds are needed until rank stabilizes.

## Optimization questions

- Can graph structure be preserved without resending it?
- How many rounds are acceptable?
- How is convergence measured?
- How do dangling nodes affect total probability mass?
