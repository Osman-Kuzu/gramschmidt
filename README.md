# gramschmidt

Classical Gram-Schmidt. Turns a list of vectors into an orthonormal basis, and raises if one of them is linearly dependent.

```python
import gramschmidt

basis = gramschmidt.gram_schmidt([[1.0, 1.0], [1.0, 0.0]])
# [0.7071, 0.7071]
# [0.7071, -0.7071]
```

`python gramschmidt.py` prints those two rows.

## What it does

For each vector, subtract its projection onto every vector already in the basis, then divide by the Euclidean norm. If the leftover length is under `1e-10`, the vector was in the span of the earlier ones and the function raises `ValueError("dependent vector")`.

All vectors must have the same length. An empty list raises `ValueError("shape")`.

## Run the tests

```
python -m unittest test_gramschmidt.py
```

The first test checks that the two output vectors are unit length and that their dot product is 0. The second feeds `[1, 0]` and `[2, 0]` and expects the dependent-vector error.

## Limits

Classical Gram-Schmidt, not the modified version, so rounding error grows with the number of vectors. No QR factorization. Both are unchecked in `ROADMAP.md`. Standard library only (`math.sqrt`).

MIT.
## Arguments

```
python gramschmidt.py 1,1 1,0
```

```
[0.7071067811865475, 0.7071067811865475]
[0.7071067811865477, -0.7071067811865474]
```

Each argument is one vector, comma-separated. No arguments still prints the example above.

`modified_gram_schmidt` subtracts the new basis vector from the vectors still waiting, which rounds better than the classical pass on longer lists. On this pair the second vector is:

```
[0.7071067811865477, -0.7071067811865474]
```
