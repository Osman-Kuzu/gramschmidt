"""gramschmidt

A set of vectors is a poor basis until it is orthonormal. gramschmidt stops on a dependent vector.

Standard library only. No network calls.
"""
import math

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

def main():
    for row in gram_schmidt([[1.0, 1.0], [1.0, 0.0]]):
        print(row)


if __name__ == "__main__":
    main()
