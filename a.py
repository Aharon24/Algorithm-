import sys

def main():
    n = int(sys.stdin.readline().strip())
    a = list(map(int, sys.stdin.readline().strip().split()))

    if n != len(a):
        print("ERROR")
        exit()
    min_m = float('inf')
    max_m = -float('inf')
    joy_1 = 0
    for i in range(n):
        if i % 2 == 0:
            joy_1 += a[i]
            min_m = min(min_m,a[i])
        else:
            joy_1 -= a[i]
            max_m= max(max_m,a[i])

    delta = max(0, 2 * (max_m - min_m))
    print(joy_1 + delta)

if __name__ == "__main__":
    main()
