def expanded_form(num):
    str_num = str(num)
    parts = []
    for i, digit in enumerate(str_num):
        if digit != "0":
            part = (digit + "0"*(len(str_num) - 1 - i)) 
            parts.append(part)
    returned = ""
    for part in parts:
        if part == parts[-1]:
            returned += part
        else:
            returned = returned + part + " + "
    return returned

print(expanded_form(5468098))