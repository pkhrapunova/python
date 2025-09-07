# mypackage/SumRange.py

def SumRange(A, B):
    if A > B:
        return 0
    sum = 0
    for num in range(A, B + 1):
        sum += num
    return sum