def register_dog(dog_name, dog_age, dog_breed):
    if not isinstance(dog_age, int): 
        print("Age must be an integer")
    elif type(dog_age) != int:
        print("Age must be an integer")
    elif dog_age < 0 or dog_age > 30:
        print("Invalid age")
    else:
        dog = {
        "name": dog_name,
        "age": dog_age,
        "breed": dog_breed
    }
        return dog
