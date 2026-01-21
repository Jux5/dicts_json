# what is a dictionary ?

def dict_examples():
    # a normal dictionary links a work (key) to a description (value)
    # there we can serach by the word (key)

    names_age = {"james" : 19,
            "joana" : 21,
            "jules" : None}
    # this links names to their age
    print(f"names_age dict: {names_age}")


    #how can i get the age of james
    print(f"age of james: {names_age['james']}")


    # How can i increate the age of james by 1
    names_age['james'] += 1
    print(f"james age after +1: {names_age['james']}")

    # how to get all keys?
    keys = names_age.keys()
    print(f"keys: {keys}")
    print(f"type of keys: {type(keys)}") # weird type
    print(f"keys as list: {list(keys)}") # better to convert to something we know

    
    # check if 'julius' is a key and if not create 'julius' with value 100
    # all three solutions below are equivalently good and work fine

    # Solution 1: using setdefault (fewest words)
    names_age.setdefault('julius', 100)

    # Solution 2: checking via list(keys)
    if 'julius' not in list(keys):
        names_age['julius'] = 100

    # Solution 3: most readable (explicit if block)
    if 'julius' not in names_age:
        names_age['julius'] = 100
