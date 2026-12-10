#pieceofcakes2
n,h,v = map(int, input().split())

if 2 <= n <= 1000 and 0 < h < n and 0 < v < n:
    h2 = n - h
    v2 = n - v
    volumen = max(h,h2) * max(v,v2) * 4
    

print(volumen)