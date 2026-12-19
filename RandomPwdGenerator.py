"""Generate a cryptographically secure random password.

Uses the ``secrets`` module (designed for passwords/tokens) instead of
``random``, whose output is predictable if its seed/state is known.
The generated password is guaranteed to contain at least one lowercase
letter, one uppercase letter, one digit and one punctuation character.
"""
import secrets
import string

# One pool per character class, so we can guarantee each class appears.
CHARACTER_CLASSES = [
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    string.punctuation,
]
ALL_CHARACTERS = "".join(CHARACTER_CLASSES)

MIN_LENGTH = len(CHARACTER_CLASSES)  # need room for one of each class


def generate_password(length):
    """Return a secure random password of ``length`` characters.

    Raises ValueError if ``length`` is too short to include one character
    from every class.
    """
    if length < MIN_LENGTH:
        raise ValueError(
            f"Password length must be at least {MIN_LENGTH} "
            "to include a lowercase letter, uppercase letter, digit "
            "and punctuation character."
        )

    # Start with one character from each class, fill the rest from the
    # full pool, then shuffle securely so the guaranteed characters
    # are not always in the same positions.
    password_chars = [secrets.choice(pool) for pool in CHARACTER_CLASSES]
    password_chars += [
        secrets.choice(ALL_CHARACTERS) for _ in range(length - MIN_LENGTH)
    ]
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def main():
    while True:
        raw_length = input("Enter desired length: ").strip()
        try:
            pwd_len = int(raw_length)
            print(generate_password(pwd_len))
            break
        except ValueError as error:
            # Covers non-numeric input and lengths below the minimum.
            print(f"Invalid length: {error} Please try again.")


if __name__ == "__main__":
    main()
