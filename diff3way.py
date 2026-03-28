#!/usr/bin/env python3
"""Three-way diff and merge."""
import sys

def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            dp[i][j] = dp[i-1][j-1]+1 if a[i-1]==b[j-1] else max(dp[i-1][j], dp[i][j-1])
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i-1] == b[j-1]: result.append(a[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] > dp[i][j-1]: i -= 1
        else: j -= 1
    return result[::-1]

def diff(base, other):
    common = set(lcs(base, other))
    added = [l for l in other if l not in common]
    removed = [l for l in base if l not in common]
    return added, removed

def merge3(base_file, left_file, right_file):
    base = open(base_file).readlines()
    left = open(left_file).readlines()
    right = open(right_file).readlines()
    la, lr = diff(base, left)
    ra, rr = diff(base, right)
    # Simple merge: apply both sets of changes
    result = []
    conflicts = 0
    for line in base:
        if line in lr and line in rr: conflicts += 1; result.append(f"<<<<<<< LEFT\n{line}=======\n{line}>>>>>>> RIGHT\n")
        elif line in lr: continue
        elif line in rr: continue
        else: result.append(line)
    return ''.join(result), conflicts

if __name__ == '__main__':
    if len(sys.argv) < 4: print("Usage: diff3way.py <base> <left> <right>"); sys.exit(1)
    result, conflicts = merge3(sys.argv[1], sys.argv[2], sys.argv[3])
    print(result, end='')
    if conflicts: print(f"\n{conflicts} conflict(s)", file=sys.stderr)
