# this project basically tell you everything about a no (the things, we know)

'''
Example:

Enter a number: 121

Analysis:
Palindrome: YES 
Prime: NO
Digits: 3
Sum of digits: 4
Sum is Even
Digit Frequency: {1: 2, 2: 1}
Nearest Palindrome: 131
Nearest Prime: 127

'''
a = int(input("Enter a no: "))
## palindrome 
dig_li = list(map(int, str(a)))
def pal(p):
    n = []
    for i in range(len(dig_li)-1, -1, -1):
        # print(dig_li[i])
        n.append(dig_li[i])
    if  n == dig_li:
        return (True)
    else:
        return(False)
# print(pal(a))
def prime(pr):
    c=0
    if pr==2:
        return True
    if  pr == 1 or pr<=0:
        return False
    for i in range(2,int(pr**0.5)+1 ):
        if pr%i==0:
            return False
    return True
# print(prime(a))
def nodig():
    return len(dig_li)
# print(nodig(a))1
def smd(sd):
    return (sum(dig_li))
# print(smd(a))
def evod(eo):
    l = smd(eo)
    if  l%2==0:
        return ("Even")
    else:
        return("Odd")
# print(evod(a))
def freq(f):
    freq = {}
    if f ==0:
        freq[0]=1
        return freq
    while f >0:
        ld = f%10
        if ld in freq:
            freq[ld]+=1
        else:
            freq[ld]=1
        f=f//10
    return freq
# print(freq(a))
def YN(val):
    if val:
        return "Yes"
    else:
        return "No"

print("Prime:" , YN(prime(a)))
print("Palindrome:" , YN(pal(a)))
print("Digits:" , (nodig()))
print("Sum of Digits:" , (smd(a)))
print("Sum of digits, even or odd: ", evod(a))
print("Frequency of each digit: " , freq(a))











