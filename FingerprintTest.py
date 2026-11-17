"""
Given two strings representing fingerprints,
determine if they are a match using the following rules:
    Each fingerprint will consist only of lowercase letters (a-z).
    Two fingerprints are considered a match if:
        They are the same length.
        The number of differing characters does not exceed 10% of the fingerprint length.
"""
def is_match(fingerprint_a, fingerprint_b):
    if len(fingerprint_a) != len(fingerprint_b):
        return False
    else:
        differences = sum(a != b for a, b in zip(fingerprint_a, fingerprint_b))
        return differences * 10 <= len(fingerprint_a)


print(is_match("helloworld", "helloworld"))# should return True.
print(is_match("helloworld", "helloworlds"))# should return False.
print(is_match("helloworld", "jelloworld"))# should return True.
print(is_match("thequickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthelazydog"))# should return True.
print(is_match("theslickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthehazydog"))# should return True.
print(is_match("thequickbrownfoxjumpsoverthelazydog", "thequickbrownfoxjumpsoverthehazycat"))# should return False.