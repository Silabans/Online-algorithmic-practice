def narcissistic( value ):
    digits = [int(n) for n in str(value)]
    desired_value = 0
    for i in digits:
        desired_value += i**len(digits)
    
    return value == desired_value

print(narcissistic(15))
