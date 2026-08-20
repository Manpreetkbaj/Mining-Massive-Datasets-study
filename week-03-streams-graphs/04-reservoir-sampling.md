# Reservoir Sampling

Uniformly sample k items from a stream without knowing total stream size.

For the i-th item:
- if i <= k, keep it
- otherwise keep it with probability k/i
- if selected, replace a random reservoir item

Useful for:
- telemetry
- logs
- data-quality sampling
