def generate_wordlist():
    base = ["madhu", "pandey", "mumbai", "bandra"]
    suffixes = ["9090", "123", "2019", "2020", "@123", "!", "90"]
    
    wordlist = []
    for b in base:
        for s in suffixes:
            wordlist.append(f"{b}{s}")
            wordlist.append(f"{b.capitalize()}{s}")
    
    # كلمات شائعة جداً في الهند
    common = ["12345678", "password123", "india123", "i_love_mumbai"]
    return list(set(wordlist + common))
