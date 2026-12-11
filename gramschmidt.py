"""gramschmidt

A set of vectors is a poor basis until it is orthonormal. gramschmidt stops on a dependent vector.

Standard library only. No network calls.
"""
import math

import sys

def gram_schmidt(vectors):
    if not vectors or any(len(v) != len(vectors[0]) for v in vectors):
        raise ValueError("shape")
    basis = []
    for v in vectors:
        w = list(v)
        for b in basis:
            dot = sum(x * y for x, y in zip(w, b))
            w = [x - dot * y for x, y in zip(w, b)]
        norm = math.sqrt(sum(x * x for x in w))
        if norm < 1e-10:
            raise ValueError("dependent vector")
        basis.append([x / norm for x in w])
    return basis


def modified_gram_schmidt(vectors):
    if not vectors or any(len(v) != len(vectors[0]) for v in vectors):
        raise ValueError("shape")
    work = [list(v) for v in vectors]
    basis = []
    for i in range(len(work)):
        norm = math.sqrt(sum(x * x for x in work[i]))
        if norm < 1e-10:
            raise ValueError("dependent vector")
        q = [x / norm for x in work[i]]
        basis.append(q)
        for j in range(i + 1, len(work)):
            dot = sum(a * b for a, b in zip(q, work[j]))
            work[j] = [b - dot * a for a, b in zip(q, work[j])]
    return basis


def main():
    if len(sys.argv) > 1:
        try:
            rows = [[float(p) for p in a.split(",")] for a in sys.argv[1:]]
            for row in gram_schmidt(rows):
                print(row)
        except (ValueError, IndexError):
            sys.stderr.write("usage: python gramschmidt.py X,Y ...\n")
            raise SystemExit(2)
        return

    for row in gram_schmidt([[1.0, 1.0], [1.0, 0.0]]):
        print(row)



if __name__ == "__main__":
    main()
