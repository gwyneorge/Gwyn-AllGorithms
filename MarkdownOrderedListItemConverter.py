def convert_list_item(markdown):
    markdown = markdown.strip()
    try:
        int(markdown[0])
    except ValueError:
        return 'Invalid format'

    if markdown[1] != ".":
        return 'Invalid format'
    return f"<li>{markdown[2:].strip()}</li>"


print(convert_list_item("1. My item"))
# should return "<li>My item</li>".
print(convert_list_item(" 1.  Another item"))
# should return "<li>Another item</li>".
print(convert_list_item("1 . invalid item"))
# should return "Invalid format".
print(convert_list_item("2. list item text"))
# should return "<li>list item text</li>".
print(convert_list_item(". invalid again"))
# should return "Invalid format".
print(convert_list_item("A. last invalid"))
# should return "Invalid format".