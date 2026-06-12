import sys
data = sys.stdin.buffer.read()
n = int(data)
print("YES" if (n & 1) == 0 and n > 2 else "NO")