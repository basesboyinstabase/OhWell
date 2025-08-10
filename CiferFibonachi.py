def fib(n):
    if n<0: raise ValueError("n must be non-negative")
    def _f(n):
        if n==0: return (0,1)
        a,b=_f(n>>1)
        c=a*(2*b-a)
        d=a*a+b*b
        return (d,c+d) if n&1 else (c,d)
    return _f(n)[0]
