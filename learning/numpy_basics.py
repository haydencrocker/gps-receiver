import numpy as np

a = np.array([1, -1, -1, 1])
b = np.roll(a, 1)

scores = []
for shift in range(4):
    score = np.dot(b, np.roll(a, shift))
    scores.append(score)

c = np.array([1, 2, 3])
print(np.tile(c, 2))
print(np.repeat(c, 2))

print(scores)
print(np.argmax(scores))
