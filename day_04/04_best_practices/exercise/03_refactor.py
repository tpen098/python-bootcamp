# TODO: Rename the class, its attributes, and its methods so they say what they do
# TODO: Format the code the PEP 8 way: spaces, blank lines, one statement per line
# TODO: Add a class docstring and type hints to every method
# Keep the behavior: the last line must still print "Mouse: 23 left"


class P:
    def __init__(s,n,q):
        s.n=n
        s.q=q
    def a(s,x): s.q+=x
    def r(s,x):
        if x>s.q: raise ValueError("not enough")
        s.q-=x
    def d(s): return s.n+": "+str(s.q)+" left"
p=P("Mouse",25)
p.a(3)
p.r(5)
print(p.d())
