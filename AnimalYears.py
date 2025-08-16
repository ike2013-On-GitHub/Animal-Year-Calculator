#!/bin/python3

def calculate_dog_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        dog_age = age * 7
        if dog_age < 40:
            print("You're age is", age, "in human years and", dog_age, "in dog years, you're still a youngster :D")
        else:
            print("You're age is", age, "in human years and", dog_age, "in dog years, you're officially old!!! (as a dog)")
        
        print("Would you like to do it again Y/N?")
        answer = input()
        if answer != "Y":
            play = "N"
        
        print("Would you like to learn more about dog aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":  
            learn(1)
            print("Would you like to take a quiz about dogs? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                dog_quiz()

def calculate_cat_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        
        if age == 1:
            cat_age = 15
        elif age == 2:
            cat_age = 24
        else:
            cat_age = 24 + (age - 2) * 4
        
        if cat_age < 40:
            print("You're age is", age, "in human years and", cat_age, "in cat years, you're still a youngster!!!(as a cat)")
        else:
            print("You're age is", age, "in human years and", cat_age, "in cat years, you're officially old!!!(as a cat)")
        
        print("Would you like to do it again? (Y/N)")
        answer = input()
        if answer != "Y":
            play = "N"

        print("Would you like to learn more about cat aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":
            learn(2)
            print("Would you like to take a quiz about cats? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                cat_quiz()

def calculate_rabbit_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        rabbit_age = age * 6
        if rabbit_age < 40:
            print("You're age is", age, "in human years and", rabbit_age, "in rabbit years, you're still a youngster :D(as a rabbit)")
        else:
            print("You're age is", age, "in human years and", rabbit_age, "in rabbit years, you're officially old!!!(as a rabbit)")
        
        print("Would you like to do it again Y/N?")
        answer = input()
        if answer != "Y":
            play = "N"

        print("Would you like to learn more about rabbit aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":
            learn(3)
            print("Would you like to take a quiz about rabbits? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                rabbit_quiz()

def calculate_goldfish_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        goldfish_age = age * 3
        if goldfish_age < 40:
            print("You're age is", age, "in human years and", goldfish_age, "in goldfish years, you're still a youngster :D!!!(as a goldfish)")
        else:
            print("You're age is", age, "in human years and", goldfish_age, "in goldfish years, you're officially old!!! (as a goldfish)")
        
        print("Would you like to do it again Y/N?")
        answer = input()
        if answer != "Y":
            play = "N"

        print("Would you like to learn more about goldfish aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":
            learn(4)
            print("Would you like to take a quiz about goldfish? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                goldfish_quiz()

def calculate_hamster_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        hamster_age = age * 4
        if hamster_age < 40:
            print("You're age is", age, "in human years and", hamster_age, "in hamster years, you're still a youngster :D!!!(as a hamster)")
        else:
            print("You're age is", age, "in human years and", hamster_age, "in hamster years, you're officially old!!! (as a hamster)")
        
        print("Would you like to do it again Y/N?")
        answer = input()
        if answer != "Y":
            play = "N"

        print("Would you like to learn more about hamster aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":
            learn(5)
            print("Would you like to take a quiz about hamsters? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                hamster_quiz()

def calculate_guineapig_age():
    play = "Y"
    while play == "Y":
        print("What is the current year?")
        current_year = int(input())
        print("What year were you born?")
        year = int(input())
        age = current_year - year
        guineapig_age = age * 4
        if guineapig_age < 40:
            print("You're age is", age, "in human years and", guineapig_age, "in guinea pig years, you're still a youngster :D!!!(as a guinea pig)")
        else:
            print("You're age is", age, "in human years and", guineapig_age, "in guinea pig years, you're officially old!!! (as a guinea pig)")
        
        print("Would you like to do it again Y/N?")
        answer = input()
        if answer != "Y":
            play = "N"

        print("Would you like to learn more about guinea pig aging? Y/N!!!")
        answer2 = input()
        if answer2 == "Y":
            learn(6)
            print("Would you like to take a quiz about guinea pigs? Y/N")
            quiz_answer = input().upper()
            if quiz_answer == "Y":
                guineapig_quiz()

def learn(animal):
    if animal == 1:
        print("A dog's age is 7 times greater than its age in human years!!!")
    elif animal == 2:
        print("Cat's are a bit more complicated to calculate because they are 15 when they are 1, and they are 24 when they are 2; then their age is always 4 plus their previous age!!!")
    elif animal == 3:
        print("A rabbit's age is 6 times greater than its age in human years!!!")
    elif animal == 4:
        print("A goldfish's age is 3 times greater than its age in human years!!!")
    elif animal == 5:
        print("A hamster's age is 4 times greater than its age in human years!!!")
    elif animal == 6:
        print("A guinea pig's age is 4 times greater than its age in human years!!!")
    else:
        print("Invalid choice!!!")

def choose_animal():
    print("Which animal age would you like to use to calculate human age?")
    print("1. Dog")
    print("2. Cat")
    print("3. Rabbit")
    print("4. Goldfish")
    print("5. Hamster")
    print("6. Guinea Pig")
    choice = int(input("Enter your choice (1-6): "))
    return choice

def calculate_age(choice):
    if choice == 1:
        calculate_dog_age()
    elif choice == 2:
        calculate_cat_age()
    elif choice == 3:
        calculate_rabbit_age()
    elif choice == 4:
        calculate_goldfish_age()
    elif choice == 5:
        calculate_hamster_age()
    elif choice == 6:
        calculate_guineapig_age()
    else:
        print("Invalid choice!!!")

def dog_quiz():
    print("What is the average lifespan of a dog in human years?")
    print("a) 10-12 years")
    print("b) 15-17 years")
    print("c) 20-22 years")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "b":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is b) 15-17 years.")

def cat_quiz():
    print("How many whiskers does the average cat have?")
    print("a) 8")
    print("b) 16")
    print("c) 24")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "b":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is b) 16.")

def rabbit_quiz():
    print("What is the term for a group of rabbits?")
    print("a) Flock")
    print("b) Herd")
    print("c) Warren")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "c":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is c) Warren.")

def goldfish_quiz():
    print("What is the average memory span of a goldfish?")
    print("a) A few hours")
    print("b) A few days")
    print("c) A few months")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "a":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is a) A few hours.")

def hamster_quiz():
    print("What is a group of hamsters called?")
    print("a) Horde")
    print("b) Troop")
    print("c) Herd")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "a":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is a) Horde.")

def guineapig_quiz():
    print("What is the typical lifespan of a guinea pig?")
    print("a) 2-3 years")
    print("b) 4-5 years")
    print("c) 6-7 years")
    answer = input("Enter your choice (a, b, or c): ").lower()
    if answer == "b":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is b) 4-5 years.")

def main():
    play = "Y"
    while play == "Y":
        animal_choice = choose_animal()
        calculate_age(animal_choice)
        play = input("Would you like to calculate the age of another animal? (Y/N): ").upper()

    print("Farewell!")
    
if __name__ == "__main__":
    main()
