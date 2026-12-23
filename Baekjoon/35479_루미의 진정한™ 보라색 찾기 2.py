colors = [i / 255 for i in map(int, input().split())]
K = 1 - max(colors)
if K == 1:
    print(0, 0, 0, 1)
else:
    print(*[(1 - i - K) / (1 - K) for i in colors], K)
