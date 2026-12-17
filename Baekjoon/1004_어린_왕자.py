for _ in range(int(input())):
    x1, y1, x2, y2 = map(int, input().split())
    print(sum(((cx - x1) ** 2 + (cy - y1) ** 2 < r**2) != ((cx - x2) ** 2 + (cy - y2) ** 2 < r**2) for cx, cy, r in (map(int, input().split()) for _ in range(int(input())))))
