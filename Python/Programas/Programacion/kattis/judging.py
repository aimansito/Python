def main():
    l, r = map(int, input().split())

    if l == 0 and r == 0:
        print("Not a moose")  # O "No es un alce"
    elif l == r:
        print(f"Even {l + r}")  # O f"Pares {l + r}"
    else:
        print(f"Odd {2 * max(l, r)}")  # O f"Impar {2 * max(l, r)}"


if __name__ == "__main__":
    main()