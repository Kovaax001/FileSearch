import re
REG_MAIL = re.compile(r"[^\s()<>\[\]:;,@\"]+@[a-z\.\-0-9]+\.[a-zA-Z]+")
def deep_search(file):
    output = ""
    split_file = file.splitlines()
    for i,lines in enumerate(split_file):
        if "@" in lines and REG_MAIL.search(lines):
            if i == 0:
                output += "\n".join(split_file[0:2])
                output += "\n\n"
            else:
                output += "\n".join(split_file[i-1:i+2])
                output += "\n\n"
    return output