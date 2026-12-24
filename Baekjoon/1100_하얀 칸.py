chess = [input().strip() for _ in range(8)]
result = sum(chess[i][j] == "F" for i in range(8) for j in range(i % 2, 8, 2))
print(result)