with open('2026/day2/input.txt', 'r') as f:
    line = f.readline().strip()

val = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6,
}
cur = 'r'
dis = 0
for move in line:
    if move == cur:
        dis+=6
    else:
        dis+=val[move]-val[cur] if val[move]>val[cur] else val[move]-val[cur]+6
    cur = move

print(dis)