"""
Solution: Integer to English Words  [Hard]

Approach
--------
Process three digits at a time using lookup lists for the small numbers.

Complexity: O(digits) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def number_to_words(num: int) -> str:
    if num == 0:
        return "Zero"
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen",
            "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    scales = ["", "Thousand", "Million", "Billion"]

    def below_1000(n):
        words = []
        if n >= 100:
            words += [ones[n // 100], "Hundred"]
            n %= 100
        if n >= 20:
            words.append(tens[n // 10])
            n %= 10
        if n:
            words.append(ones[n])
        return words

    result = []
    for scale in scales:
        chunk = num % 1000      # the last three digits
        if chunk:
            result = below_1000(chunk) + ([scale] if scale else []) + result
        num //= 1000
    return " ".join(result)
