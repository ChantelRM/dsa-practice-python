"""
Solution: Shortest Palindrome  [Hard]

Approach
--------
The longest palindromic prefix equals the last value of the KMP failure
table on s + '#' + reverse(s).

Complexity: O(n) time with KMP (O(n^2) is a fine first answer)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_palindrome(s: str) -> str:
    # Find the longest palindromic prefix with the KMP "failure" table of  s + '#' + reverse(s)
    combined = s + "#" + s[::-1]
    fail = [0] * len(combined)
    for i in range(1, len(combined)):
        k = fail[i - 1]
        while k and combined[i] != combined[k]:
            k = fail[k - 1]
        if combined[i] == combined[k]:
            k += 1
        fail[i] = k
    longest_prefix = fail[-1]            # length of the longest palindromic prefix
    return s[longest_prefix:][::-1] + s  # reverse the leftover and put it in front
