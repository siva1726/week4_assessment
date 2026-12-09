
import numpy as np

# Input data: 4 tokens, 4 dimensions
X = np.array([
    [1, 0, 1, 0],
    [0, 1, 0, 1],
    [1, 1, 1, 0],
    [2, 1, 0, 1]
], dtype=float)

# Two attention heads
def attention(Q, K, V):
    d = K.shape[1]
    scores = Q @ K.T / np.sqrt(d)

    exp_scores = np.exp(
        scores - np.max(scores, axis=1, keepdims=True)
    )
    weights = exp_scores / np.sum(
        exp_scores, axis=1, keepdims=True
    )

    output = weights @ V
    return output, weights


# Head 1: First two dimensions
Q1 = X[:, :2]
K1 = X[:, :2]
V1 = X[:, :2]

head1, weights1 = attention(Q1, K1, V1)

# Head 2: Last two dimensions
Q2 = X[:, 2:]
K2 = X[:, 2:]
V2 = X[:, 2:]

head2, weights2 = attention(Q2, K2, V2)

# Concatenate both heads
concatenated = np.concatenate((head1, head2), axis=1)

# Output projection
W_O = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
], dtype=float)

final_output = concatenated @ W_O

print("Head 1 Output:")
print(head1)

print("\nHead 2 Output:")
print(head2)

print("\nConcatenated Output:")
print(concatenated)

print("\nOutput Projection:")
print(W_O)

print("\nFinal Multi-Head Attention Output:")
print(final_output)

print("\nOutput Shape:", final_output.shape)
