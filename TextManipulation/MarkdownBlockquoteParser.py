def parse_blockquote(markdown):
    parsed_markdown = markdown.strip()[1:].lstrip()
    return f"<blockquote>{parsed_markdown}</blockquote>"


print(parse_blockquote("> This is a quote"))
#  should return "<blockquote>This is a quote</blockquote>".
print(parse_blockquote(" > This is also a quote"))
#  should return "<blockquote>This is also a quote</blockquote>".
print(parse_blockquote("  >    So  Is  This"))
#  should return "<blockquote>So  Is  This</blockquote>".