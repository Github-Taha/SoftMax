# SoftMax

A small Python script that implements a softmax function with an optional temperature parameter.

## Requirements

- Python 3

## Usage

Run the script directly:

```bash
python main.py
```

By default, `main.py` computes the softmax of a sample list and prints the result.

## Function

`softMax(ar: list[float], T: float = 1) -> list[float]`

- `ar`: Input list of numeric values.
- `T`: Temperature value (default: `1`). Higher values make the output distribution flatter; lower values make it sharper.

### Example

```python
from main import softMax

print(softMax([-1, 3, -6, -1, 2, 3, 6, -4], 1))
```

## Notes

- Values smaller than or equal to `0.00000001` are rounded down to `0.0` in the output.
