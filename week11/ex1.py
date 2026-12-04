def T1(n):
    return 0.0045*n**3
def T2(n):
    return 0.36*n**2+.15*n
n=1
while T2(n)>=T1(n):
    n+=1
print(f'T1({n}):{T1(n):.3f}')
print(f'T2({n}):{T2(n):.3f}')
