import re

def parse_bold(markdown):
    pattern = r"\*\*|__|[^*_]+"
    split_markdown = re.findall(pattern, markdown)

    if len(split_markdown) <= 2:
        return 'Invalid input'

    invalid_bold = False
    closing_tag = False
    return_text = ''
    for index, word in enumerate(split_markdown):
        if word == "**" or word == "__":
            if closing_tag:
                if invalid_bold:
                    return_text += split_markdown[index-2] + split_markdown[index-1] + word
                else:
                    return_text += "<b>" + split_markdown[index-1] + "</b>"
                invalid_bold = False
                closing_tag = False
            else:
                closing_tag = True
        elif closing_tag and word != word.strip():
            invalid_bold = True
        elif not closing_tag:
            return_text += word
    return return_text

def parse_bold_v2(markdown):
    # regex substitution with a backreference
    return re.sub(r"(\*\*|__)(\S(?:.*?\S)?)\1", r"<b>\2</b>", markdown)

print(parse_bold("**This is bold**"))
# should return "<b>This is bold</b>".
print(parse_bold("__This is also bold__"))
# should return "<b>This is also bold</b>".
print(parse_bold("**This is not bold **"))
# should return "**This is not bold **".
print(parse_bold("__ This is also not bold__"))
# should return "__ This is also not bold__".
print(parse_bold("The **quick** brown fox __jumps__ over the **lazy** dog."))
# should return "The <b>quick</b> brown fox <b>jumps</b> over the <b>lazy</b> dog.".