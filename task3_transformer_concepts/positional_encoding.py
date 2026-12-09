
import numpy as np
import matplotlib.pyplot as plt
import os

# 10 positions and 8 dimensions
positions = np.arange(10)[:, np.newaxis]
dimensions = np.arange(8)[np.newaxis, :]

# Calculate angle rates
angle_rates = 1 / np.power(
    10000,
    (2 * (dimensions // 2)) / 8
)

angle_rads = positions * angle_rates

# Create positional encoding
pos_encoding = np.zeros((10, 8))

pos_encoding[:, 0::2] = np.sin(angle_rads[:, 0::2])
pos_encoding[:, 1::2] = np.cos(angle_rads[:, 1::2])

print("Positional Encoding (10 x 8):")
print(np.round(pos_encoding, 4))

print("\nOutput Shape:", pos_encoding.shape)

# Plot positional encoding
plt.figure(figsize=(10, 5))

plt.imshow(pos_encoding, cmap="viridis", aspect="auto")

plt.xlabel("Embedding Dimension")
plt.ylabel("Position")
plt.title("Sinusoidal Positional Encoding")

plt.colorbar(label="Encoding Value")
plt.xticks(range(8))
plt.yticks(range(10))

plt.tight_layout()

# Save plot
os.makedirs("outputs", exist_ok=True)
plt.savefig("outputs/positional_encoding.png")

plt.show()

print("\nPlot saved: outputs/positional_encoding.png")
