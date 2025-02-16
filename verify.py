import re

regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'


def email(a):
    global t
    t = None
    if re.fullmatch(regex, a):
        t = True
    else:
        t = False
    return t


def password(p):
    a, b, c, d = 0, 0, 0, 0
    if 6 <= len(p) <= 12:
        for i in p:
            if i.islower():
                a = +1
            if i.isupper():
                b = +1
            if i.isdigit():
                c = +1
            if i.isalnum():
                d = +1
        if a > 0 and b > 0 and c > 0 and d > 0:
            return True
        else:
            return False
    else:
        return False


def aadhar(n):
    n = str(n)
    a = 0
    try:
        for i in n:
            if i.isdigit():
                a = a + 1
        if a == 12:
            return True
        else:
            return False
    except:
        return False


def pan(a):
    b, c = 0, 0
    if len(a) == 10:
        for i in a:
            if i.isupper():
                b = b + 1
            if i.isdigit():
                c = c + 1
        if b + c == 10:
            return True
        else:
            return False
    else:
        return False
