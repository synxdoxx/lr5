import pytest

def fib(n):
    l = [0, 1]
    if n <= 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for i in range(2, n):
        a, b = b, a + b
        l.append(b)
    return l


def fact(n):
    s = 1
    for i in range(2, n + 1):
        s*=i
    return s

def calc(a, b, sgn):
    if sgn == '+':
        return a + b
    elif sgn == '-':
        return a - b
    elif sgn == '*':
        return a * b
    elif sgn == '/':
        return a / b

def sred(lst):
    s = 0
    for i in range(len(lst)):
        s += lst[i]
    return s / len(lst)


def lucky(n):
    summ = 0
    while n != 0:
        summ+=n % 10
        n = n // 10
    if summ % 7 == 0:
        return 1
    else:
        return 0

