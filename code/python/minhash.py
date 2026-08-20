import random

def minhash_signature(items, num_hashes=64, max_id=1000003):
    signature = [float("inf")] * num_hashes

    random.seed(42)
    params = [
        (
            random.randint(1, max_id - 1),
            random.randint(0, max_id - 1)
        )
        for _ in range(num_hashes)
    ]

    for x in items:
        for i, (a, b) in enumerate(params):
            signature[i] = min(
                signature[i],
                (a * x + b) % max_id
            )

    return signature
