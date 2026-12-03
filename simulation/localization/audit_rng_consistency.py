import numpy as np

N_STEPS = 100
N_SEEDS = 30
STEP_LENGTH = 0.5
WHEEL_STD = 0.05

sequential_results = []
vectorized_results = []

for seed in range(N_SEEDS):
    heading_rng = np.random.default_rng(seed)
    headings = heading_rng.normal(0, 0.05, N_STEPS)

    gt = np.zeros((N_STEPS, 2))
    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]), np.sin(headings[i])
        ])
        gt[i] = gt[i-1] + delta

    # Method A: sequential draws
    rng_a = np.random.default_rng(seed + 10000)
    wheel_a = np.zeros((N_STEPS, 2))

    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]), np.sin(headings[i])
        ])
        noise = rng_a.normal(0, WHEEL_STD, 2)
        wheel_a[i] = wheel_a[i-1] + delta + noise

    # Method B: vectorized draws
    rng_b = np.random.default_rng(seed + 10000)
    noise_matrix = rng_b.normal(0, WHEEL_STD, (N_STEPS, 2))
    wheel_b = np.zeros((N_STEPS, 2))

    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]), np.sin(headings[i])
        ])
        wheel_b[i] = wheel_b[i-1] + delta + noise_matrix[i]

    error_a = np.linalg.norm(wheel_a - gt, axis=1)
    error_b = np.linalg.norm(wheel_b - gt, axis=1)

    sequential_results.append(error_a.mean())
    vectorized_results.append(error_b.mean())

print("=" * 70)
print("RNG CONSISTENCY AUDIT")
print("=" * 70)
print(f"Sequential mean:  {np.mean(sequential_results):.8f}")
print(f"Vectorized mean:  {np.mean(vectorized_results):.8f}")
print(f"Mean difference:  {np.mean(vectorized_results)-np.mean(sequential_results):.8f}")
print(f"Max seed difference: {np.max(np.abs(np.array(vectorized_results)-np.array(sequential_results))):.8f}")
print("IDENTICAL:", np.allclose(sequential_results, vectorized_results))
