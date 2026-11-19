def convert(heading):
    heading=heading.lstrip()
    number_of_headings = len(heading) - len(heading.lstrip('#'))
    if number_of_headings > 6 or heading.lstrip('#').startswith(' ') == False:
        return 'Invalid format'

    return f'<h{number_of_headings}>'+heading.lstrip('#').lstrip()+f'</h{number_of_headings}>'

print(convert("# My heading"))

print(convert("# My level 1 heading")) # should return "<h1>My level 1 heading</h1>".
print(convert("My heading")) # should return "Invalid format".
print(convert("##### My level 5 heading")) # should return "<h5>My level 5 heading</h5>".
print(convert("#My heading")) # should return "Invalid format".
print(convert("  ###  My level 3 heading")) # should return "<h3>My level 3 heading</h3>".
print(convert("####### My level 7 heading")) # should return "Invalid format".
print(convert("## My #2 heading")) # should return "<h2>My #2 heading</h2>"