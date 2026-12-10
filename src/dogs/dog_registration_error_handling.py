def register_dog(dog_name, dog_breed):
    while True:
        try:
            dog_age = int(input("Dog age: "))
            if dog_age < 0 or dog_age > 30:
                print ("Invalid age")
            else:
                print(f"The dog's age is {dog_age}")
                break

        except ValueError:
            print("Please enter a valid integer")


    dog = {
        "name": dog_name,
        "age": dog_age,
        "breed": dog_breed
    }
    return dog
