"""Finite-field arithmetic over GF(p^n), implemented with polynomial residues."""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product, combinations
from math import isqrt

Poly = tuple[int, ...]  # coefficients, low degree first


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a or [0])


@dataclass
class Step:
    title: str
    detail: str


class Field:
    def __init__(self, p: int, n: int, modulus: Poly):
        if not is_prime(p):
            raise ValueError("p tub son bo‘lishi kerak.")
        if n < 1 or n > 32:
            raise ValueError("Kengaytma darajasi 1…32 oralig‘ida bo‘lsin.")
        self.p, self.n = p, n
        self.mod = trim(int(x) % p for x in modulus)
        if len(self.mod) != n + 1 or self.mod[-1] != 1:
            raise ValueError(f"Modul polinom monik va darajasi {n} bo‘lishi kerak.")
        if not self.is_irreducible(self.mod):
            raise ValueError("Kiritilgan modul polinom keltirilmaydi. Keltirilmaydigan polinom tanlang.")
        self.q = p ** n

    def zero(self): return (0,) * self.n
    def one(self): return (1,) + (0,) * (self.n - 1)
    def normalize(self, a):
        a = [int(x) % self.p for x in a]
        if len(a) > self.n:
            a = list(self.reduce(tuple(a)))
        return tuple((a + [0] * self.n)[:self.n])

    def add(self, a, b): return tuple((x+y) % self.p for x,y in zip(a,b))
    def sub(self, a, b): return tuple((x-y) % self.p for x,y in zip(a,b))
    def neg(self, a): return tuple((-x) % self.p for x in a)

    def reduce(self, a):
        a = list(trim(x % self.p for x in a))
        while len(a) > self.n:
            c = a[-1] % self.p
            shift = len(a) - self.n - 1
            if c:
                for i in range(self.n):
                    a[shift+i] = (a[shift+i] - c*self.mod[i]) % self.p
            a.pop()
        return self.normalize(a)

    def mul(self, a, b):
        return self.mul_steps(a,b)[0]

    def mul_steps(self, a, b):
        tmp = [0] * (2*self.n - 1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: tmp[i+j] = (tmp[i+j] + x*y) % self.p
        expanded=[]
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c=x*y % self.p
                if not c: continue
                degree=i+j
                term=(str(c) if degree==0 else ("" if c==1 else f"{c}·")+"x"+("" if degree==1 else f"^{degree}"))
                expanded.append(term)
        expansion=" + ".join(expanded)
        detail=f"{poly_text(a)}·{poly_text(b)} = {expansion or '0'}."
        if len(expanded)>64:
            detail=f"{poly_text(a)}·{poly_text(b)} = {poly_text(tmp)}; ko‘paytma hadlari p modulida yig‘ildi."
        steps=[Step("Ko‘phadlarni yoyish", detail)]
        work=list(trim(tmp))
        while len(work)>self.n:
            degree=len(work)-1;factor=work[-1]%self.p;shift=degree-self.n
            if factor:
                quotient=[0]* (shift+1);quotient[shift]=factor
                before=tuple(work)
                for i,c in enumerate(self.mod):work[shift+i]=(work[shift+i]-factor*c)%self.p
                work=list(trim(work))
                steps.append(Step("Modul bo‘yicha kamaytirish", f"{poly_text(before)} − ({poly_text(quotient)})·({poly_text(self.mod)}) = {poly_text(work)}."))
            else:work.pop()
        result=self.normalize(work)
        steps.append(Step("Yakuniy qoldiq", f"Darajasi {self.n} dan kichik natija: {poly_text(result)}."))
        return result,steps

    def pow(self, a, exponent):
        return self.pow_steps(a, exponent)[0]

    def pow_steps(self, a, exponent):
        """Binary exponentiation with a user-readable trace."""
        trace=[]
        if exponent < 0:
            inverse, inverse_trace = self.inv_steps(a)
            trace.extend(inverse_trace)
            trace.append(Step("Manfiy daraja", f"a^{exponent}=(a⁻¹)^{abs(exponent)}; a⁻¹={poly_text(inverse)}."))
            a, exponent = inverse, -exponent
        result, base, bit = self.one(), a, 0
        trace.append(Step("Boshlanish", f"Natija r=1, asos b={poly_text(base)}, daraja e={exponent} (ikkilik: {bin(exponent)})."))
        while exponent:
            if exponent & 1:
                old=result
                result=self.mul(result,base)
                trace.append(Step(f"{bit+1}-bit = 1", f"r←r·b: {poly_text(old)}·{poly_text(base)} mod m(x) = {poly_text(result)}."))
            else:
                trace.append(Step(f"{bit+1}-bit = 0", "Bu bitda joriy asos natijaga ko‘paytirilmaydi."))
            exponent >>= 1
            if exponent:
                old=base
                base=self.mul(base,base)
                trace.append(Step("Asosni kvadratlash", f"b←b² mod m(x): {poly_text(old)}² mod m(x) = {poly_text(base)}."))
            bit+=1
        trace.append(Step("Yakun", f"Darajali ifoda qiymati {poly_text(result)}."))
        return result, trace

    def inv_steps(self, a):
        if a == self.zero(): raise ZeroDivisionError("Nol elementning teskarisi mavjud emas.")
        # Polynomial extended Euclid: s*a + t*m = gcd(a,m).
        r0,r1 = self.mod, trim(a); s0,s1=(0,),(1,); t0,t1=(1,),(0,)
        trace=[Step("Boshlang‘ich holat", f"r₀={poly_text(r0)}, r₁={poly_text(r1)}; s₀=0, s₁=1.")]
        while r1 != (0,):
            old_r0,old_r1=r0,r1
            q,r = divmod_poly(old_r0,old_r1,self.p)
            r0,r1 = r1,r
            s0,s1 = s1, poly_sub(s0,poly_mul(q,s1,self.p),self.p)
            t0,t1 = t1, poly_sub(t0,poly_mul(q,t1,self.p),self.p)
            trace.append(Step(
                "Evklid qadami",
                f"{poly_text(old_r0)} = ({poly_text(q)})·({poly_text(old_r1)}) + ({poly_text(r)}). "
                f"Yangi Bézout koeffitsiyentlari: s={poly_text(s1)}, t={poly_text(t1)}."
            ))
        if len(r0) != 1 or r0[0] == 0: raise ArithmeticError("Modul bilan umumiy bo‘luvchi 1 chiqmadi.")
        scale = pow(r0[0], -1, self.p)
        s0 = trim(c * scale % self.p for c in s0)
        t0 = trim(c * scale % self.p for c in t0)
        inv=self.reduce(s0)
        trace.append(Step("Bézout ayniyati", f"1 = ({poly_text(s0)})·({poly_text(a)}) + ({poly_text(t0)})·({poly_text(self.mod)})."))
        trace.append(Step("Natijani modulga keltirish", f"s(x)={poly_text(s0)}; s(x) mod m(x)={poly_text(inv)}."))
        trace.append(Step("Tekshiruv", f"a(x)·a⁻¹(x) mod m(x) = {poly_text(self.mul(a,inv))} = 1."))
        return inv,trace

    def inv(self,a): return self.inv_steps(a)[0]
    def div(self,a,b): return self.mul(a,self.inv(b))

    def eval_poly(self, coeffs, x):
        h=self.zero(); steps=[Step("Boshlanish", "Horner hisobida h=0 dan boshlaymiz; koeffitsiyentlar eng yuqori darajadan olinadi.")]
        for c in reversed(coeffs):
            before=h; h=self.add(self.mul(h,x),self.normalize((c,)))
            steps.append(Step("Horner qadami", f"h ← h·x₀ + {self.elem_text(self.normalize((c,)))}; {self.elem_text(before)}·{self.elem_text(x)} + {self.elem_text(self.normalize((c,)))} = {self.elem_text(h)}."))
        return h,steps

    def element(self, code):
        out=[0]*self.n
        for i in range(self.n): out[i],code=code%self.p,code//self.p
        return tuple(out)

    def elements(self, limit=4096):
        if self.q>limit: raise ValueError(f"Maydonda {self.q} ta element bor. Jadval uchun yuqori chegara {limit}.")
        return [self.element(i) for i in range(self.q)]

    def irreducible_steps(self):
        # Rabin criterion over F_p.
        x=(0,1)
        xp=x; checks=[]
        for k in range(1,self.n+1):
            xp=poly_mod_pow(xp,self.p,self.mod,self.p)
            if self.n % k == 0 and self.n // k in prime_divisors(self.n):
                g=poly_gcd(poly_sub(xp,x,self.p),self.mod,self.p)
                checks.append(f"gcd(x^(p^{k})−x, m)={poly_text(g)}")
        final=poly_sub(xp,divmod_poly(x,self.mod,self.p)[1],self.p)==(0,)
        return final and all(s.endswith("=1") for s in checks), checks

    def is_irreducible(self, f):
        n=len(f)-1
        if n==1:return True
        x=(0,1); xp=x
        checks=[]
        for k in range(1,n+1):
            xp=poly_mod_pow(xp,self.p,f,self.p)
            if n%k==0 and n//k in prime_divisors(n):
                checks.append(poly_gcd(poly_sub(xp,x,self.p),f,self.p)==(1,))
        return xp==x and all(checks)

    def elem_text(self,a, variable="x"):
        terms=[]
        for i,c in reversed(list(enumerate(a))):
            if not c:continue
            if i==0: term=str(c)
            else:
                coeff="" if c==1 else f"{c}·"
                term=coeff+(variable if i==1 else f"{variable}^{i}")
            terms.append(term)
        return " + ".join(terms) if terms else "0"

    def coeff_bits(self,a):
        if self.p!=2:return str(a)
        return "".join(str(x) for x in reversed(a))


def prime_divisors(n):
    out=set(); d=2
    while d*d<=n:
        if n%d==0:
            out.add(d)
            while n%d==0:n//=d
        d+=1
    if n>1:out.add(n)
    return out


def poly_add(a,b,p):
    out=[0]*max(len(a),len(b))
    for i in range(len(out)):out[i]=((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p
    return trim(out)

def poly_sub(a,b,p):
    out=[0]*max(len(a),len(b))
    for i in range(len(out)):out[i]=((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p
    return trim(out)

def poly_mul(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%p
    return trim(out)

def divmod_poly(a,b,p):
    a=list(trim(a));b=trim(b)
    if b==(0,):raise ZeroDivisionError
    q=[0]*max(1,(len(a)-len(b)+1)); inv=pow(b[-1],-1,p)
    while len(a)>=len(b) and trim(a)!=(0,):
        c=a[-1]*inv%p;shift=len(a)-len(b);q[shift]=c
        for i,x in enumerate(b):a[shift+i]=(a[shift+i]-c*x)%p
        a=list(trim(a))
    return trim(q),trim(a)

def poly_gcd(a,b,p):
    a,b=trim(a),trim(b)
    while b!=(0,):_,r=divmod_poly(a,b,p);a,b=b,r
    inv=pow(a[-1],-1,p)
    return trim(x*inv%p for x in a)

def poly_mod_pow(a,e,m,p):
    r=(1,);a=divmod_poly(a,m,p)[1]
    while e:
        if e&1:r=divmod_poly(poly_mul(r,a,p),m,p)[1]
        a=divmod_poly(poly_mul(a,a,p),m,p)[1];e>>=1
    return r

def poly_text(a,var="x"):
    a=trim(a);parts=[]
    for i,c in reversed(list(enumerate(a))):
        if not c:continue
        if i==0:t=str(c)
        else:t=("" if c==1 else str(c)+"·")+var+("" if i==1 else f"^{i}")
        parts.append(t)
    return " + ".join(parts) if parts else "0"

def parse_poly(text,p):
    """Parse x^n + ... using a restricted, safe polynomial grammar."""
    import re
    s=text.lower().replace("×", "*").replace("·","*")
    s=re.sub(r"\s+", "", s)
    if p < 2: raise ValueError("p kamida 2 bo‘lishi kerak.")
    if not re.fullmatch(r"[+-]?(?:\d+(?:\*?x(?:\^\d+)?)?|x(?:\^\d+)?)(?:[+-](?:\d+(?:\*?x(?:\^\d+)?)?|x(?:\^\d+)?))*", s):
        raise ValueError("Polinom noto‘g‘ri yozilgan. Masalan: x^2 + x + 1.")
    s=s.replace("-","+-")
    terms=s.split("+");out={}
    for term in terms:
        if not term:continue
        if "x" not in term:
            c=int(term)%p;degree=0
        else:
            left,right=term.split("x",1);left=left.rstrip("*")
            c=1 if left in ("","+") else -1 if left=="-" else int(left)%p
            degree=int(right[1:]) if right.startswith("^") else 1
        if degree>10000: raise ValueError("Polinom darajasi 10 000 dan oshmasin.")
        out[degree]=(out.get(degree,0)+c)%p
    return trim(out.get(i,0) for i in range(max(out,default=0)+1))

def find_irreducible(p,n,limit=250000):
    if n==1:return (0,1)
    tried=0
    # Prefer fewer terms, then the lowest exponents and coefficients.
    # A nonzero constant is necessary for an irreducible polynomial of degree > 1.
    def candidates():
        for count in range(1, n+1):
            for degrees in combinations(range(1, n), count-1):
                positions = (0,) + degrees
                for coefficients in product(range(1,p), repeat=count):
                    low = [0] * n
                    for degree, coefficient in zip(positions, coefficients):
                        low[degree] = coefficient
                    yield tuple(low) + (1,)
    for f in candidates():
        tried+=1
        if tried>limit:break
        # Rabin criterion
        x=(0,1);v=x;checks=[]
        for k in range(1,n+1):
            v=poly_mod_pow(v,p,f,p)
            if n%k==0 and n//k in prime_divisors(n):checks.append(poly_gcd(poly_sub(v,x,p),f,p)==(1,))
        if v==x and all(checks):return f
    raise ValueError("Polinom topilmadi. p·n katta bo‘lsa, keltirilmaydigan polinomni qo‘lda kiriting.")

