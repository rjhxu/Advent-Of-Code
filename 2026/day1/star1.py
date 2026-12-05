with open('2026/day1/input.txt', 'r') as f:
    lines = [line.strip() for line in f]

freq = {}
for line in lines:
    if line in freq:
        freq[line] += 1
    else:
        freq[line] = 1

dd = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]
ratio=1
for k,v in dd:
    ratio *= int(k)
print(ratio)