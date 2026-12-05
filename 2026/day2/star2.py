import collections
with open('2026/day2/input.txt', 'r') as f:
    line = f.readline().strip()
rank = {char: i for i, char in enumerate("rvbgyo")}

line="".join(sorted(line, key=lambda x: rank[x]))
#print(line)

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

