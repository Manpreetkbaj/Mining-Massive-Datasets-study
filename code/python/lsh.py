from collections import defaultdict

def lsh_candidates(signatures, bands, rows):
    buckets = defaultdict(list)

    for item_id, signature in signatures.items():
        for band in range(bands):
            start = band * rows
            end = start + rows
            key = (band, tuple(signature[start:end]))
            buckets[key].append(item_id)

    candidates = set()

    for members in buckets.values():
        if len(members) < 2:
            continue

        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                candidates.add(tuple(sorted((members[i], members[j]))))

    return candidates
