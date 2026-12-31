from ca_code import generate_ca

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

