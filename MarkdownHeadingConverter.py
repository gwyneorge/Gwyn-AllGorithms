def convert(heading):
    heading=heading.lstrip()
    number_of_headings = len(heading) - len(heading.lstrip('#'))
    if number_of_headings > 6 or heading.lstrip('#').startswith(' ') == False:
        return 'Invalid format'

    return f'<h{number_of_headings}>'+heading.lstrip('#').lstrip()+f'</h{number_of_headings}'

print(convert("# My heading"))