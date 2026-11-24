def is_valid_message(message: str, validation: str)->bool:
    parsed = ''
    for m in message.split(' '):
        parsed += m[:1]

    return parsed.lower() == validation.lower()

print(is_valid_message("hello world", "hw")) # True.
print(is_valid_message("ALL CAPITAL LETTERS", "acl")) # True.
print(is_valid_message("Coding challenge are boring.", "cca")) # False.
print(is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD")) # True.
print(is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT")) # False.