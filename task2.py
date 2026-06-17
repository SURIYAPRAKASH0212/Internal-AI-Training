import numpy as np

hours_studied = np.array([1, 2, 3, 5, 6, 8])
actual_marks = np.array([10, 19, 28, 38, 51, 60])
new_students = [4, 7, 9]

best_weight = None
best_bias = None
lowest_mse = float('inf')

for weight in range(1, 21):
    for bias in range(-10, 11):

        predicted = weight * hours_studied + bias
        mse = np.mean((predicted - actual_marks) ** 2)

        if mse < lowest_mse:
            lowest_mse = mse
            best_weight = weight
            best_bias = bias

print("Best Weight:", best_weight)
print("Best Bias:", best_bias)
print("Lowest MSE:", lowest_mse)

print("\nPredictions:")

for hrs in new_students:
    predicted_marks = best_weight * hrs + best_bias
    print(f"Student studied {hrs} hrs → predicted marks: {predicted_marks}")