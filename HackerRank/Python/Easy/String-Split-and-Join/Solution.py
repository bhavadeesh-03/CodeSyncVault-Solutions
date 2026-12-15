

def split_and_join(s):
    # write your code here
    return "-".join(s.split(' '))

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
