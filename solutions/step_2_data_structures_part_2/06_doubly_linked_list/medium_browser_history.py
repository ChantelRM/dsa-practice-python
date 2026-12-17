"""
Solution: Browser History  [Medium]

Approach
--------
A doubly linked list of pages with a 'current' pointer. back/forward just
walk prev/next.

Complexity: visit O(1); back/forward O(steps)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



class _Page:
    def __init__(self, url):
        self.url = url
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self, homepage: str):
        self.current = _Page(homepage)

    def visit(self, url: str) -> None:
        page = _Page(url)
        page.prev = self.current
        self.current.next = page  # the old 'forward' pages are dropped
        self.current = page

    def back(self, steps: int) -> str:
        while steps > 0 and self.current.prev:
            self.current = self.current.prev
            steps -= 1
        return self.current.url

    def forward(self, steps: int) -> str:
        while steps > 0 and self.current.next:
            self.current = self.current.next
            steps -= 1
        return self.current.url
