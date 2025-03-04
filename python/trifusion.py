#tri fusion

def sousTriFusion(A, p, r):
    if p < r - 1:
        q = (p + r) // 2
        sousTriFusion(A, p, q)
        sousTriFusion(A, q, r)
        fusion(A, p, q, r)

def fusion(A, p, q, r):
    n1 = q - p
    n2 = r - q
    Ag = [0] * (n1 + 1)
    Ad = [0] * (n2 + 1)
    indiceG = 0
    indiceD = 0
    i = p
    while i < r:
        if indiceG == n1:
            A[i] = Ad[indiceD]