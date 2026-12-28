import re

def to_screaming_snake_case(variable_name):
    words = re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", variable_name)
    return "_".join(word.upper() for word in words)


print(to_screaming_snake_case("userEmail"))
# should return "USER_EMAIL".
print(to_screaming_snake_case("UserPassword"))
# should return "USER_PASSWORD".
print(to_screaming_snake_case("user_id"))
# should return "USER_ID".
print(to_screaming_snake_case("user-address"))
# should return "USER_ADDRESS".
print(to_screaming_snake_case("username"))
# should return "USERNAME".
print(to_screaming_snake_case("my_variable_name"))
# should return "MY_VARIABLE_NAME".