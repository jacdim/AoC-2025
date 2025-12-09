import re

def isInvalid(text):
    text = str(text)
    return bool(re.fullmatch(r"^(.+?)\1+$", text))


def splitInHalf(text):
    length = len(text)
    midpoint = length // 2
    first_half = text[:midpoint]
    second_half = text[midpoint:]
    
    return first_half, second_half

with open('day2_input.txt', 'r') as f:
    line = f.readline();
    
ranges = line.split(',')
print(ranges)
    
invalidIds = []

for idRange in ranges:
    
    (startStr, endStr) = idRange.split('-')
    start = int(startStr)
    end = int(endStr)
    for i in range(start, end + 1):
        if isInvalid((i)):
            print(i)
            invalidIds.append(i)
        # if len(str(i)) % 2 != 0:
        #     continue
        # else: 
        #     firstHalf, secondHalf = splitInHalf(str(i))
        #     if(firstHalf == secondHalf):
        #         invalidIds.append(i)
                
                
print(sum(invalidIds))
            