"""Verify the published 56 by 56 regulator minor with an integer determinant."""

def residue_rows(prime, root):
    conductor = 7 * 43 * 361
    assert pow(root, conductor, prime) == 1
    assert all(pow(root, conductor // p, prime) != 1 for p in (7, 43, 19))
    terms = []
    for modulus, gen, order in ((7, 3, 6), (43, 3, 42), (361, 2, 342)):
        partial = conductor // modulus
        coordinate = partial * pow(partial, -1, modulus)
        terms.append([pow(root, coordinate * pow(gen, k, modulus), prime) for k in range(order)])
    norms = [[1] * 19 for _ in range(3)]
    for i, u in enumerate(terms[0]):
        for j, v in enumerate(terms[1]):
            uv = (u*v) % prime
            for k, w in enumerate(terms[2]):
                a, b = (i+j-2*k) % 3, k % 19
                norms[a][b] = norms[a][b] * (1-uv*w) % prime
    smaller = [1] * 19
    norm_root = pow(root, 301, prime)
    for k in range(342):
        v = pow(norm_root, pow(2, k, 361), prime)
        smaller[k % 19] = smaller[k % 19]*(1-v) % prime
    log_table = {pow(norm_root, i, prime): i for i in range(361)}
    assert len(log_table) == 361
    def local_log(a):
        return log_table[pow(a, (prime-1)//361, prime)]
    smaller = list(map(local_log, smaller))
    norms = [list(map(local_log, row)) for row in norms]
    for x in range(3):
        for y in range(19):
            row = [(norms[(x+a)%3][(y+b)%19] - norms[(x+a+1)%3][(y+b)%19]) % 361
                   for a in range(2) for b in range(19)]
            row += [(smaller[(y+b)%19] - smaller[(y+b+1)%19]) % 361 for b in range(18)]
            yield row


def determinant(rows):
    data = [row.copy() for row in rows]
    sign = previous = 1
    for k in range(len(data)-1):
        pivot = next(i for i in range(k, len(data)) if data[i][k])
        if pivot != k:
            data[k], data[pivot] = data[pivot], data[k]
            sign = -sign
        top = data[k]
        for row in data[k+1:]:
            for j in range(k+1, len(data)):
                num = top[k]*row[j] - row[k]*top[j]
                value, rem = divmod(num, previous)
                assert rem == 0
                row[j] = value
            row[k] = 0
        previous = top[k]
    return sign*data[-1][-1]


def verify():
    rows = list(residue_rows(1086611, 702571)) + list(residue_rows(1303933, 305154))
    indices = [*range(37), *range(38,56), 57]
    assert len(rows) == 114 and len(indices) == len(rows[0]) == 56
    minor = determinant([rows[i] for i in indices]) % 361
    assert minor == 152, minor
    return minor


if __name__ == "__main__":
    print(verify())
