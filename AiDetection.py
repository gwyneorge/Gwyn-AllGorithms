import re

def detect_ai(text):
    condition = [
        two_or_more_sets_of_parenthesis(text),
        three_or_more_words_with_seven_or_more_letters(text),
        two_or_more_dashes(text),
        separated_by_a_single_space_and_only_consist_of_letters_a_to_z(text),
    ]

    if any(condition):
        return 'AI'

    return 'Human'




def two_or_more_dashes(text):
    return text.count("-") >= 2

def two_or_more_sets_of_parenthesis(text):
    return text.count("(") >= 2 and text.count(")") >= 2

def three_or_more_words_with_seven_or_more_letters(text):
    words = re.findall(r"[A-Za-z]+", text)
    condition_accuracies = 0
    for word in words:
        if len(word) >= 7:
            condition_accuracies += 1
        if condition_accuracies >= 3:
            break
    return condition_accuracies >= 3


def separated_by_a_single_space_and_only_consist_of_letters_a_to_z(text):
    return re.fullmatch(r"[a-z]+(?: [a-z]+)*", text) is True

print(detect_ai("The quick brown fox jumped over the lazy dog."))
#should return "Human".
print(detect_ai("The hypersonic brown fox - jumped (over) the lazy dog."))
#should return "Human".
print(detect_ai("Yes - you're right! I made a mistake there - let me try again."))
#should return "AI".
print(detect_ai("The extraordinary students were studying vivaciously."))
#should return "AI".
print(detect_ai("The (excited) student was (coding) in the library."))
#should return "AI".