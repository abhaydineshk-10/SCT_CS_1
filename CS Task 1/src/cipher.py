"""
cipher.py
---------
Core Caesar Cipher logic — pure functions with no GUI dependency.
"""


def encrypt(text: str, shift: int) -> str:
    """
    Encrypt *text* using the Caesar Cipher algorithm.

    Each alphabetic character is shifted forward in the alphabet by *shift*
    positions (wrapping around).  Non-alphabetic characters are preserved as-is.

    Parameters
    ----------
    text  : str   Plain-text message to encrypt.
    shift : int   Number of positions to shift (any integer; normalised mod 26).

    Returns
    -------
    str  Cipher-text string.

    Examples
    --------
    >>> encrypt("Hello, World!", 3)
    'Khoor, Zruog!'
    >>> encrypt("xyz", 3)
    'abc'
    """
    shift = shift % 26
    result: list[str] = []
    for ch in text:
        if ch.isupper():
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        elif ch.islower():
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(ch)
    return "".join(result)


def decrypt(text: str, shift: int) -> str:
    """
    Decrypt *text* that was encrypted with the Caesar Cipher using *shift*.

    This is the inverse of :func:`encrypt`.

    Parameters
    ----------
    text  : str   Cipher-text message to decrypt.
    shift : int   Shift value used during encryption.

    Returns
    -------
    str  Recovered plain-text string.

    Examples
    --------
    >>> decrypt("Khoor, Zruog!", 3)
    'Hello, World!'
    """
    return encrypt(text, -shift)


def get_cipher_map(shift: int, mode: str = "encrypt") -> dict[str, str]:
    """
    Return the full A-Z substitution mapping for a given *shift* and *mode*.

    Parameters
    ----------
    shift : int   Shift value (1–25).
    mode  : str   ``'encrypt'`` (forward shift) or ``'decrypt'`` (backward shift).

    Returns
    -------
    dict[str, str]  Mapping from each plain-text letter to its cipher letter.
    """
    effective = shift % 26 if mode == "encrypt" else (-shift) % 26
    return {
        chr(65 + i): chr((i + effective) % 26 + 65)
        for i in range(26)
    }


def brute_force(text: str) -> list[tuple[int, str]]:
    """
    Return all 25 possible decryptions of *text* (shifts 1–25).

    Useful when the shift value is unknown.

    Parameters
    ----------
    text : str  Cipher-text to analyse.

    Returns
    -------
    list[tuple[int, str]]  List of (shift, decrypted_text) pairs.
    """
    return [(s, decrypt(text, s)) for s in range(1, 26)]
