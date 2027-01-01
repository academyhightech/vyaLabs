"""Seçmeli: h(k) = ((a k + b) mod p) mod m ailesini bütün a ve b değerleriyle inceler."""
from fractions import Fraction


def family(p, m):
    for a in range(1, p):
        for b in range(p):
            yield lambda k, a=a, b=b: (a * k + b) % p % m


def collision_rate(p, m, x, y):
    """Rastgele seçilen fonksiyonda iki farklı anahtarın çakışma olasılığı."""
    return Fraction(sum(h(x) == h(y) for h in family(p, m)), p * (p - 1))


def mean_hit_cost(p, m, keys):
    """Zincir başına ekleme sonrasında başarılı aramanın aile ortalaması."""
    total = 0
    for h in family(p, m):
        lengths = {}
        for key in keys:
            bucket = h(key)
            lengths[bucket] = lengths.get(bucket, 0) + 1
        total += sum(size * (size + 1) // 2 for size in lengths.values())
    return Fraction(total, p * (p - 1) * len(keys))


if __name__ == "__main__":
    print(float(collision_rate(101, 5, 1, 6)))
    print(float(mean_hit_cost(101, 5, range(1, 47, 5))))
