g1 = 0b1111111111
g2 = 0b1111111111


for i in range(10):
    out1 = g1 & 1
    sel = ((g2 >> 4) ^ (g2 >> 8)) & 1
    chip = out1 ^ sel
    print(chip, end = '')
    newbit1 = (g1 ^ (g1 >> 7)) & 1 #taps @ 0,7
    newbit2 = (g2 ^ (g2 >> 1) ^ (g2 >> 2) ^ (g2 >> 4)  ^ (g2 >> 7) ^ (g2 >> 8)) & 1 #taps @ 0,1,2,4,7,8
    g1 = (g1 >> 1) | (newbit1 << 9)
    g2 = (g2 >> 1) | (newbit2 << 9)
