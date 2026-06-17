import numpy as np
import matplotlib.pyplot as plt

hours_studied = np.array([1, 2, 3, 5, 6, 8])
actual_marks = np.array([10, 19, 28, 38, 51, 60])

weights = range(1, 21)
mse_values = []

best_weight = None
lowest_mse = float('inf')

for weight in weights:
    predicted = weight * hours_studied
    mse = np.mean((predicted - actual_marks) ** 2)

    mse_values.append(mse)

    if mse < lowest_mse:
        lowest_mse = mse
        best_weight = weight

print("Best Weight:", best_weight)
print("Lowest MSE:", lowest_mse)

plt.figure(figsize=(8, 5))
plt.plot(weights, mse_values, marker='o')
plt.title("Weight vs MSE")
plt.xlabel("Weight")
plt.ylabel("MSE")
plt.grid(True)
plt.show()