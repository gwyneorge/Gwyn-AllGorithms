"""
Given two strings representing fingerprints, determine if they are a match using the following rules:

    Each fingerprint will consist only of lowercase letters (a-z).
    Two fingerprints are considered a match if:
        They are the same length.
        The number of differing characters does not exceed 10% of the fingerprint length.
"""
def is_match(fingerprint_a, fingerprint_b):

    return fingerprint_a



is_match("helloworld", "helloworld")# should return True.
is_match("helloworld", "helloworlds")# should return False.
is_match("helloworld", "jelloworld")# should return True.
is_match("thequickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthelazydog")# should return True.
is_match("theslickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthehazydog")# should return True.
is_match("thequickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthehazycat")# should return False.