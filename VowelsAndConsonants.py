def count(s):
    VOWELS = ['a','e','i','o','u']
    vowels_count = 0
    consonants_count = 0
    for letter in s:
        if not letter.isalpha():
            continue
        elif letter in VOWELS:
            vowels_count += 1
        else:
            consonants_count += 1

    return [vowels_count, consonants_count]

print(count("Hello World"))
print(count("Python"))
print(count("JavaScript"))
print(count("freeCodeCamp"))
print(count("Hello, World!"))
print(count("The quick brown fox jumps over the lazy dog."))