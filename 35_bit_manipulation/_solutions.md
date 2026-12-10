# Solutions: 35_bit_manipulation

Try for 15 minutes before you read these.

## 01_bits_and_masks.py

```python
def ex_set_bit(n: int, position: int) -> int:
    return n | (1 << position)

def ex_clear_bit(n: int, position: int) -> int:
    return n & ~(1 << position)

def ex_permission_text(digit: int) -> str:
    return "".join(letter if digit & mask else "-"
                   for letter, mask in zip("rwx", (4, 2, 1)))

def ex_pack_rgb(red: int, green: int, blue: int) -> int:
    return (red << 16) | (green << 8) | blue
```
