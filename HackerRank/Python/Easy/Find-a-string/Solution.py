def count_substring(string, sub_string):
    n = len(sub_string)
    c = 0
    for i in range(len(string) - n + 1):
        r = string[i:i+n]
        if r == sub_string:
            c += 1
    return c

