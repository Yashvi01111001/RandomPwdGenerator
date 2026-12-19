# RandomPwdGenerator

Generates a cryptographically secure random password containing a mix of
lowercase letters, uppercase letters, digits and punctuation.

## Usage

```bash
python RandomPwdGenerator.py
# Enter desired length: 16
# e.g. Kx7!pQ2@zLm9#vR4
```

The minimum length is 4, so that at least one character from each class
(lowercase, uppercase, digit, punctuation) can be included. Invalid or
too-short lengths are rejected with a message instead of crashing.

## Why `secrets` instead of `random`?

Python's `random` module is a deterministic PRNG meant for simulations —
if an attacker can guess or recover its seed/state, past and future
outputs become predictable. The [`secrets`](https://docs.python.org/3/library/secrets.html)
module is designed specifically for passwords and tokens and draws from
the operating system's cryptographic randomness source.

## Tests

```bash
pip install pytest
pytest test_RandomPwdGenerator.py
```
