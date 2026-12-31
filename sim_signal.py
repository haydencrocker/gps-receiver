import numpy as np
from ca_code import generate_ca

chips = np.array(generate_ca(1))
code_pm = 1 - 2 * chips

stretched = np.repeat(code_pm, 4)
delayed = np.roll(stretched, 1000) 

scores = [] 
for shift in range(4092):
    score = np.dot(delayed, np.roll(stretched, shift))
    scores.append(score)

print(np.argmax(scores))
print(len(stretched))
print(stretched[:12])
