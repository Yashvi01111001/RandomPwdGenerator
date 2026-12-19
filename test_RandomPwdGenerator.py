"""Tests for RandomPwdGenerator.

Run with:
    pip install pytest
    pytest test_RandomPwdGenerator.py
"""
import string

import pytest

from RandomPwdGenerator import generate_password


@pytest.mark.parametrize("length", [4, 8, 12, 16, 32, 64])
def test_password_has_requested_length(length):
    assert len(generate_password(length)) == length


def test_password_contains_every_character_class():
    for _ in range(100):
        password = generate_password(12)
        assert any(c in string.ascii_lowercase for c in password)
        assert any(c in string.ascii_uppercase for c in password)
        assert any(c in string.digits for c in password)
        assert any(c in string.punctuation for c in password)


def test_passwords_are_not_all_identical():
    passwords = {generate_password(16) for _ in range(50)}
    assert len(passwords) > 45  # collisions should be essentially impossible


@pytest.mark.parametrize("length", [0, 1, 3, -5])
def test_too_short_length_raises(length):
    with pytest.raises(ValueError):
        generate_password(length)
