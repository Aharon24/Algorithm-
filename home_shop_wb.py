import sys

def main():

    data = input().split()
    if len(data) > 6 or len(data) < 6:
        exit()
    a, b, c, t0, t1, t2 = map(int, data)

    total1 = a/t0 + c/t1 + b/t2
    total2 = b/t0 + c/t1 + a/t2

    total3 = a/t0 + a/t1 + b/t0 + b/t1
    total4 = b/t0 + b/t1 + a/t0 + a/t1

    total5 = a/t0 + c/t0 + c/t1 + a/t2
    total6 = b/t0 + c/t0 + c/t1 + b/t2
    print(total1)
    print(total2)
    print(total3)
    print(total4)
    print(total5)
    print(total6)
    print(f"{min(total1, total2, total3, total4, total5, total6):.15f}")

if __name__ == '__main__':
    main()