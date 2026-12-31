import numpy as np

a = np.array([1, -1, -1, 1])
b = np.roll(a, 1)

scores = []
for shift in range(4):
    score = np.dot(b, np.roll(a, shift))
    scores.append(score)

print(scores)
print(np.argmax(scores))
