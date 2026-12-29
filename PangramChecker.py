alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
sentence=input("enter sentence").lower()
for i in range(0,26):
    if(alphabets[i] not in sentence):
        print("not pangram")
        break
    else:
        continue

else:
    print("pangram")

