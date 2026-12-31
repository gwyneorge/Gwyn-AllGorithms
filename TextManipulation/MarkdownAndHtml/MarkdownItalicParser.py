import re

def parse_italics(markdown):
    pattern = r"\*|_|[^*_]+"
    split_markdown = re.findall(pattern, markdown)

    if len(split_markdown) <= 2:
        return 'Invalid input'

    invalid_bold = False
    closing_tag = False
    return_text = ''
    for index, word in enumerate(split_markdown):
        if word == "*" or word == "_":
            if closing_tag:
                if invalid_bold:
                    return_text += split_markdown[index-2] + split_markdown[index-1] + word
                else:
                    return_text += "<i>" + split_markdown[index-1] + "</i>"
                invalid_bold = False
                closing_tag = False
            else:
                closing_tag = True
        elif closing_tag and word != word.strip():
            invalid_bold = True
        elif not closing_tag:
            return_text += word
    return return_text

print(parse_italics("*This is italic*"))
# should return "<i>This is italic</i>".
print(parse_italics("_This is also italic_"))
# should return "<i>This is also italic</i>".
print(parse_italics("*This is not italic *"))
# should return "*This is not italic *".
print(parse_italics("_ This is also not italic_"))
# should return "_ This is also not italic_".
print(parse_italics("The *quick* brown fox _jumps_ over the *lazy* dog."))
# should return "The <i>quick</i> brown fox <i>jumps</i> over the <i>lazy</i> dog.".