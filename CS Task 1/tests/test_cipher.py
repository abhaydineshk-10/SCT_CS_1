"""
tests/test_cipher.py
--------------------
Unit tests for the Caesar Cipher core logic.

Run with:
    python -m pytest tests/
"""

import pytest

from src.cipher import encrypt, decrypt, get_cipher_map, brute_force


# ── encrypt ───────────────────────────────────────────────────────────────────

class TestEncrypt:
    def test_basic_lowercase(self):
        assert encrypt("abc", 3) == "def"

    def test_basic_uppercase(self):
        assert encrypt("ABC", 3) == "DEF"

    def test_wrap_around(self):
        assert encrypt("xyz", 3) == "abc"
        assert encrypt("XYZ", 3) == "ABC"

    def test_preserves_non_alpha(self):
        assert encrypt("Hello, World! 123", 3) == "Khoor, Zruog! 123"

    def test_shift_zero(self):
        assert encrypt("Hello", 0) == "Hello"

    def test_shift_26_is_identity(self):
        assert encrypt("Hello", 26) == "Hello"

    def test_shift_greater_than_26(self):
        assert encrypt("abc", 29) == encrypt("abc", 3)

    def test_empty_string(self):
        assert encrypt("", 5) == ""

    def test_only_spaces(self):
        assert encrypt("   ", 10) == "   "

    def test_negative_shift(self):
        assert encrypt("def", -3) == "abc"


# ── decrypt ───────────────────────────────────────────────────────────────────

class TestDecrypt:
    def test_basic_roundtrip(self):
        original = "Hello, World!"
        assert decrypt(encrypt(original, 13), 13) == original

    def test_all_shifts_roundtrip(self):
        msg = "The quick brown fox jumps over the lazy dog."
        for shift in range(1, 26):
            assert decrypt(encrypt(msg, shift), shift) == msg

    def test_decrypt_known(self):
        assert decrypt("Khoor", 3) == "Hello"


# ── get_cipher_map ────────────────────────────────────────────────────────────

class TestGetCipherMap:
    def test_encrypt_map_length(self):
        m = get_cipher_map(3, "encrypt")
        assert len(m) == 26

    def test_encrypt_map_shift3(self):
        m = get_cipher_map(3, "encrypt")
        assert m["A"] == "D"
        assert m["Z"] == "C"

    def test_decrypt_map_is_inverse(self):
        enc = get_cipher_map(7, "encrypt")
        dec = get_cipher_map(7, "decrypt")
        for plain, cipher in enc.items():
            assert dec[cipher] == plain


# ── brute_force ───────────────────────────────────────────────────────────────

class TestBruteForce:
    def test_returns_25_candidates(self):
        results = brute_force("Khoor")
        assert len(results) == 25

    def test_correct_shift_recovers_plaintext(self):
        original = "Hello"
        encrypted = encrypt(original, 3)
        results   = dict(brute_force(encrypted))
        assert results[3] == original

    def test_shifts_range(self):
        shifts = [s for s, _ in brute_force("Test")]
        assert shifts == list(range(1, 26))
