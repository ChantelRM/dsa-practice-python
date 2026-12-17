from typing import Any, Dict, List, Optional, Set, Tuple



class BrowserHistory:
    """
    Browser History  [Medium]

    The problem
    -----------
    Build the back and forward buttons of a web browser.

    You start on a homepage. Visiting a new page throws away all the 'forward'
    pages. Going back or forward moves as many steps as you ask, but stops at
    the oldest or newest page.

    A doubly linked list is a great fit: each page knows the page before it and
    the page after it.

    Methods you must write
    ----------------------
    BrowserHistory(homepage): start on this page.
    visit(url): go to a new page. Clears all forward history. Returns None.
    back(steps): move back up to `steps` pages and return the url you end on.
    forward(steps): move forward up to `steps` pages and return the url you end
        on.

    Examples
    --------
    h = BrowserHistory('home.com')
    h.visit('a.com'); h.visit('b.com')
    h.back(1)     -> 'a.com'
    h.forward(1)  -> 'b.com'
    h.back(10)    -> 'home.com'  (can't go further than the start)

    Aim for
    -------
    visit O(1); back/forward O(steps)

    Hint
    ----
    Keep a pointer to the CURRENT page. Visiting makes a new node after current
    and forgets everything that was after it.
    """

    def __init__(self, homepage: str):
        # TODO: create the first page here
        pass

    def visit(self, url: str) -> None:
        raise NotImplementedError

    def back(self, steps: int) -> str:
        raise NotImplementedError

    def forward(self, steps: int) -> str:
        raise NotImplementedError
