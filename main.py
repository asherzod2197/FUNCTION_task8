# 21
def indeks_topish(lst, element):
    return lst.index(element) if element in lst else -1

# 22
def bosh_harflar(matn):
    return matn.upper()

# 23
def toq_sonlar(lst):
    return [x for x in lst if x % 2 != 0]

# 24
def kvadratga_oshir(lst):
    return [x ** 2 for x in lst]

# 25
import random
def tasodifiy_element(lst):
    return random.choice(lst)

# 26
def xonalar_soni(n):
    return len(str(abs(n)))

# 27
def belgilar_soni(s):
    return len(s)

# 28
def royxat_string(lst):
    return " ".join(str(x) for x in lst)

# 29
def sozlarni_teskari(matn):
    return " ".join(matn.split()[::-1])

# 30
def musbat_sonlar(lst):
    return [x for x in lst if x > 0]

print(indeks_topish([1, 2, 3, 4], 3))
print(bosh_harflar("salom dunyo"))
print(toq_sonlar([1, 2, 3, 4, 5]))
print(kvadratga_oshir([1, 2, 3, 4]))
print(tasodifiy_element([10, 20, 30, 40]))
print(xonalar_soni(12345))
print(belgilar_soni("Python"))
print(royxat_string([1, 2, 3]))
print(sozlarni_teskari("Men Python o'rganaman"))
print(musbat_sonlar([-1, 2, -3, 4]))
