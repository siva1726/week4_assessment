
import numpy as np

# Step 1: Create Query (Q), Key (K), Value (V) matrices
Q = np.array([
    [1, 0],
    [0, 1],
    [1, 1],
    [2, 1]
], dtype=float)

K = np.array([
    [1, 0],
    [0, 1],
    [1, 1],
    [2, 1]
], dtype=float)

V = np.array([
    [10, 0],
    [0, 10],
    [10, 10],
    [20, 10]
], dtype=float)

# Step 2: Calculate scaling factor
d = K.shape[1]
scale = np.sqrt(d)

# Step 3: Calculate attention scores
scores = Q @ K.T / scale

# Step 4: Apply row-wise softmax
def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=1, keepdims=True)

attention_weights = softmax(scores)

# Step 5: Calculate attention output
output = attention_weights @ V

# Step 6: Display results
print("Attention Scores:")
print(scores)

print("\nAttention Weights (4x4):")
print(attention_weights)

print("\nRow Sums:")
print(np.sum(attention_weights, axis=1))

print("\nAttention Output:")
print(output)

# Step 7: Verify each row sums to 1
assert np.allclose(np.sum(attention_weights, axis=1), 1.0)

print("\nVerification: Every row sums to 1.0")
