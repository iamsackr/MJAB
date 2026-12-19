"""Stub: X browser posting disabled in Manthan package.
Copy the real x_browser.py from the Social Kit Tools repo if X posting is needed.
"""

def has_x_browser_credentials() -> bool:
    return False

def post_x_via_browser(*args, **kwargs):
    raise RuntimeError("x_browser.py not included in Manthan package")
