# Number Sequence Generator (Python)

A simple Python function that generates a sequence of integers from 1 up to a specified number.

## How It Works

1. Accepts an integer `n` as input.
2. Returns an empty list if `n` is less than 1.
3. Uses `range()` to generate numbers from 1 to `n`.
4. Converts the sequence into a list and returns it.

## Usage

Run the script:

```bash
python number_sequence.py
```

## Example

```text
1 to 8: 1 2 3 4 5 6 7 8
```

## Technical Details

- **Language:** Python 3
- **Function:** `one_to_n(n)`
- **Sequence generation:** Uses `range(1, n + 1)`.
- **Edge case:** Returns an empty list for values less than 1.
- **Return type:** List of integers.
- **Time complexity:** O(n)
- **Space complexity:** O(n)
