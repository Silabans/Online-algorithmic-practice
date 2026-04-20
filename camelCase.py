def to_camel_case(text):
    clean = text.replace("_", "-") if "_" in text else text
    split_text = clean.split("-")
    for i, w in enumerate(split_text[1:]):
        split_text[i+1] = w.capitalize()
        
    Camel_case = "".join(split_text)
    return Camel_case
    
print(to_camel_case("please-subscribe-and-like"))
        
    