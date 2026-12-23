def solution(a, b):
    match a % 2 + b % 2:
        case 0:
            return abs(a - b)
        case 1:
            return 2 * (a + b)
        case 2:
            return a**2 + b**2
