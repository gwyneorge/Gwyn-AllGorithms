import re


def generate_signature(name, title, company):

    first_letter = name[0]
    prefix = '::'

    if re.findall("[a-i]", first_letter, re.IGNORECASE):
        prefix = '>>'
    elif re.findall("[j-r]", first_letter, re.IGNORECASE):
        prefix = '--'

    return f'{prefix}{name}, {title} at {company}'

print(generate_signature("Quinn Waverly", "Founder and CEO", "TechCo"))
# should return "--Quinn Waverly, Founder and CEO at TechCo".
print(generate_signature("Alice Reed", "Engineer", "TechCo"))
# should return ">>Alice Reed, Engineer at TechCo".
print(generate_signature("Tina Vaughn", "Developer", "example.com"))
# should return "::Tina Vaughn, Developer at example.com".
print(generate_signature("B. B.", "Product Tester", "AcmeCorp"))
# should return ">>B. B., Product Tester at AcmeCorp".
print(generate_signature("windstorm", "Cloud Architect", "Atmospheronics"))
# should return "::windstorm, Cloud Architect at Atmospheronics".