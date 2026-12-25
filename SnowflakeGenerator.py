"""
Given a multi-line string that uses newline characters (\n) to represent a line break,
return a new string where each line is mirrored horizontally and attached to the end of the original line.
Mirror a line by reversing all of its characters, including spaces.

For example, given "* \n *\n* ", which logs to the console as:

*
 *
*

Return "*  *\n ** \n*  *", which logs to the console as:

*  *
 **
*  *

Take careful note of the whitespaces in the given and returned strings. Be sure not to trim any of them.
"""

def generate_snowflake(crystals):
    if "\n" not in crystals:
        return crystals + crystals[::-1]

    crystals = crystals.split("\n")
    new_snowflakes = []
    for crystal in crystals:
        new_snowflakes.append(crystal + crystal[::-1])
    return "\n".join(new_snowflakes)

print(generate_snowflake("* \n *\n* "))
# should return "*  *\n ** \n*  *".
print(generate_snowflake("X=~"))
# should return "X=~~=X".
print(generate_snowflake(" X  \n  v \nX--=\n  ^ \n X  "))
# should return " X    X \n  v  v  \nX--==--X\n  ^  ^  \n X    X ".
print(generate_snowflake("*   *\n * * \n* * *\n * * \n*   *"))
# should return "*   **   *\n * *  * * \n* * ** * *\n * *  * * \n*   **   *".
print(generate_snowflake("*  -\n * -\n*  -"))
# should return "*  --  *\n * -- * \n*  --  *".