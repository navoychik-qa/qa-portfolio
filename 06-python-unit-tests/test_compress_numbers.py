
#### Файл 2: `06-python-unit-tests/test_compress_numbers.py`
А это уже сам код (файл с расширением `.py`):

```python
import pytest


def compress_numbers(numbers):
    if not numbers:
        return []

    result = [numbers[0]]
    for number in numbers[1:]:
        if number != result[-1]:
            result.append(number)

    return result


@pytest.mark.parametrize(
    "input_data, expected",
    [
        ([], []),
        ([5], [5]),
        ([1, 2, 3], [1, 2, 3]),
        ([1, 1, 1, 1], [1]),
        ([1, 1, 2, 2, 3], [1, 2, 3]),
        ([0, 0, 1, 1, 0], [0, 1, 0]),
        ([-1, -1, 0, 0, -1], [-1, 0, -1]),
        ([1, 2, 1, 1, 2], [1, 2, 1, 2]),
        ([1.5, 1.5, 2.5], [1.5, 2.5]),
    ],
)
def test_compress_numbers(input_data, expected):
    assert compress_numbers(input_data) == expected


def test_does_not_mutate_original_array():
    data = [1, 1, 2, 2, 3]
    original = data.copy()

    compress_numbers(data)

    assert data == original


def test_returns_new_array():
    data = [1, 1, 2]
    result = compress_numbers(data)

    assert result is not data
