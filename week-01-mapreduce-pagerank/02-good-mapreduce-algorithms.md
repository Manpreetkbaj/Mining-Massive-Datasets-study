# What Makes a Good MapReduce Algorithm?

A good sequential algorithm is not automatically a good distributed algorithm.

## Important criteria

### 1. Communication cost
Network transfer is expensive.

### 2. Number of rounds
Each distributed job has scheduling, I/O and synchronization overhead.

### 3. Load balance
One reducer receiving most keys becomes a bottleneck.

### 4. Data locality
Move computation to data when possible.

### 5. Associativity
Operations such as sum/min/max can often be partially aggregated using combiners.

## Example

Bad:
send every transaction to one reducer.

Better:
partition by customer or key and aggregate locally first.
