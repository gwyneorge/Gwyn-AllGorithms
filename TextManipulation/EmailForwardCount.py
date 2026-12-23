import re

def email_chain_count(subject):
    pattern = r"\b(?:re:|fw:|fwd:)"
    matches = re.findall(pattern, subject, flags=re.IGNORECASE)
    return len(matches)

print(email_chain_count("Re: Meeting Notes"))
# should return 1.
print(email_chain_count("Meeting Notes"))
# should return 0.
print(email_chain_count("Re: re: RE: rE: Meeting Notes"))
# should return 4.
print(email_chain_count("Re: Fwd: Re: Fw: Re: Meeting Notes"))
# should return 5.
print(email_chain_count("re:Ref:fw:re:review:FW:Re:fw:report:Re:FW:followup:re:summary:Fwd:Re:fw:NextStep:RE:FW:re:Project:Fwd:Re:fw:Notes:RE:re:Update:FWD:Re:fw:Summary") )
# should return 23.