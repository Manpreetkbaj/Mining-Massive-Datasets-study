# MapReduce Fundamentals

MapReduce is a programming model for processing very large datasets across distributed machines.

## Core abstraction

```text
Input
  ↓
Map
  ↓
Shuffle / Group by Key
  ↓
Reduce
  ↓
Output
```

## Mapper

Transforms an input record into zero or more key/value pairs.

Example: word count

```text
"The cat sat"

map:
(cat, 1)
(sat, 1)
```

## Shuffle

All values belonging to the same key are grouped together.

```text
cat -> [1,1,1,1]
```

## Reducer

Aggregates grouped values.

```text
(cat, 4)
```

## Why MapReduce matters

A good MapReduce algorithm minimizes:
- network shuffle
- number of rounds/jobs
- skew
- intermediate-data size
- random access
- synchronization
