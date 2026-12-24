def parse_image(markdown):
    alt,src = markdown.split("](")
    alt = alt[2:]
    src = src[:-1]
    return f"<img src=\"{src}\" alt=\"{alt}\">"




# For example, given "![Cute cat](cat.png)" return '<img src="cat.png" alt="Cute cat">';

print(parse_image("![Cute cat](cat.png)"))
# should return '<img src="cat.png" alt="Cute cat">'.
print(parse_image("![Rocket Ship](https://freecodecamp.org/cdn/rocket-ship.jpg)"))
# should return '<img src="https://freecodecamp.org/cdn/rocket-ship.jpg" alt="Rocket Ship">'.
print(parse_image("![Cute cats!](https://freecodecamp.org/cats.jpeg)"))
# should return '<img src="https://freecodecamp.org/cats.jpeg" alt="Cute cats!">'.