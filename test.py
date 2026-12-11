from calc.arrays import fill
from calc.sorting import quick,heap,merge
import time


ar = fill(20_000,-1000,1000,1)

def fan(f):
    t1 = time.perf_counter()
    q = f(ar.copy())
    t1 = time.perf_counter() - t1
    print(t1)
    print(f,q[:6])

fan(merge)
fan(quick)
fan(heap)
t = time.perf_counter()
h = heap(ar.copy())
t = time.perf_counter() - t
#print(t)
#print(heap,h[:6])

t = time.perf_counter()
m = merge(ar.copy())
t = time.perf_counter()-t
#print(t)
#print(merge,m[:6])
