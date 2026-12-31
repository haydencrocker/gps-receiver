stages = {
    1: (2, 6),   2: (3, 7),   3: (4, 8),   4: (5, 9),
    5: (1, 9),   6: (2, 10),  7: (1, 8),   8: (2, 9),
    9: (3, 10), 10: (2, 3),  11: (3, 4),  12: (5, 6),
   13: (6, 7),  14: (7, 8),  15: (8, 9),  16: (9, 10),
   17: (1, 4),  18: (2, 5),  19: (3, 6),  20: (4, 7),
   21: (5, 8),  22: (6, 9),  23: (1, 3),  24: (4, 6),
   25: (5, 7),  26: (6, 8),  27: (7, 9),  28: (8, 10),
   29: (1, 6),  30: (2, 7),  31: (3, 8),  32: (4, 9),
}

def generate_ca(prn):

    g1 = 0b1111111111
    g2 = 0b1111111111

    stage1 = stages[prn][0]
    stage2 = stages[prn][1]
    tap1 = 10 - stage1
    tap2 = 10 - stage2

    chips = []
    for i in range(1023):
        out1 = g1 & 1
        sel = ((g2 >> tap1) ^ (g2 >> tap2)) & 1
        chip = out1 ^ sel
        chips.append(chip)
        newbit1 = (g1 ^ (g1 >> 7)) & 1 #taps @ 0,7
        newbit2 = (g2 ^ (g2 >> 1) ^ (g2 >> 2) ^ (g2 >> 4)  ^ (g2 >> 7) ^ (g2 >> 8)) & 1 #taps @ 0,1,2,4,7,8
        g1 = (g1 >> 1) | (newbit1 << 9)
        g2 = (g2 >> 1) | (newbit2 << 9)

    return chips

for prn in range(1, 33):
    chips = generate_ca(prn)
    print(chips[:10])
    print(len(chips))

    code_pm = []
    for chip in chips:
        newchip = 1 - 2 * chip
        code_pm.append(newchip)

    scores = []
    for shift in range(1023):
        total = 0
        for i in range(1023):
            total = total + (code_pm[(i + shift) % 1023] * code_pm[i])
        scores.append(total)

    print(set(scores))

