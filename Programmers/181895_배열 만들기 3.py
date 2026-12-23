def solution(arr, intervals):
    return [x for a, b in intervals for x in arr[a : b + 1]]
