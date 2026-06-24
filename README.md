# Missing Letter Finder

A simple, efficient Python function to calculate the missing letter from a sequence of consecutive characters.

---

## 📋 Description

The `find_missing_letter` function analyzes a list of sorted, sequential letters and determines if an element has been skipped. It immediately identifies and returns the single missing letter in the sequence.

For example, if you pass the list `['O', 'Q', 'R', 'S']` into the function, it detects that **'P'** is missing:
1. Expected sequence: `O ➔ P ➔ Q ➔ R ➔ S`
2. Received sequence: `O ➔ Q ➔ R ➔ S`

Therefore, the missing letter returned is **'P'**.

---

## 🚀 How It Works

The script leverages ASCII value translations to find gaps in the character sequence:
* It reads the numerical boundaries using `ord()` on the first (`chars[0]`) and last (`chars[-1]`) elements.
* It iterates through the expected numeric range using a `for` loop.
* It converts the loop values back into characters using `chr()` to check for their presence in the original list, returning the missing character the moment a gap is found.

---

## 🛠️ Usage

To use this function in your own Python projects, place `missing_letter.py` in your project folder and import it:

```python
from missing_letter import find_missing_letter

# Example 1: Test with a missing uppercase letter
print(find_missing_letter(['O', 'Q', 'R', 'S']))  # Output: 'P'

# Example 2: Test with lowercase letters
print(find_missing_letter(['a', 'b', 'c', 'e']))  # Output: 'd'
