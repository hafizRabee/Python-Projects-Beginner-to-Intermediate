def create_acronym(phrase):
    skip = {"and", "of", "the"}
    result = ""
    
    for word in phrase.lower().split():
        if word not in skip:
            result += word[0]
            
    return result.upper()

user_phrase = input("Enter phrase: ")
print(f"Acronym: {create_acronym(user_phrase)}")
