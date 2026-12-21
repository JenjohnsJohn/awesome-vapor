# Awesome Vapor

Reject invalid quantities before accepting a Swift order.

## Decision

A decoded Int can still be negative. Compare a Content model with one that also uses Validatable and checks the requested range. Validate the request before applying changes and use a test client to verify the rejection path.

## Reading path

1. [Decode Content](https://docs.vapor.codes/basics/content/)
2. [Add business validation](https://docs.vapor.codes/basics/validation/)
3. [Exercise the application](https://docs.vapor.codes/advanced/testing/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def valid(quantity):
    return type(quantity) is int and 1 <= quantity <= 50

assert valid(1) and valid(50)
assert not valid(51) and not valid(0)
assert not valid(True) and not valid("2")
```

## Limitations

Only the quantity rule is modeled. Decoding failures, content negotiation and inventory checks require additional tests. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
