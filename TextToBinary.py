def texttobinary(text):
    for i in text:
        print(f"{ord(i):08b}", end=" ")
    print("\nTotal characters:", len(text))
    print("Total bits:", len(text) * 8)

text = input("enter name:").replace(" ", "")
texttobinary(text)
