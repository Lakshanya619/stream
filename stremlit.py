import datetime
import random

print("Hello, I am your AI study buddy! How can I help you?")
print("First of all, Let's know about yourself.")
name = input("What is your name? ")
print(f"Nice to meet you, {name}! Let's get started with our study session.")


flashcards_db = {
    "Science": {
        "What is the chemical symbol for water?": "H2O",
        "What is the speed of light?": "299,792,458 meters per second",
        "What is the largest mammal?": "Blue whale",
        "What is the chemical symbol for gold?": "Au",
        "What is the powerhouse of the cell?": "Mitochondria",
        "What planet is known as the Red Planet?": "Mars"
    },
    "Math": {
        "What is the square root of 16?": "4",
        "What is the smallest prime number?": "2",
        "What is the formula for calculating the area of a circle?": "A = πr^2",
        "What is the square of 27?": "729",
        "What is the value of Pi up to 2 decimal places?": "3.14",
        "What is a triangle with all three sides equal called?": "Equilateral triangle"
    },
    "Geography & History": {
        "What is the capital of France?": "Paris",
        "Who was the first President of the United States?": "George Washington",
        "Which is the longest river in the world?": "Nile",
        "In which country are the ancient pyramids of Giza located?": "Egypt"
    }
}

while True:
    print("\nWhat would you like:")
    print("1. Study tips")
    print("2. Check time")
    print("3. Flashcards")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        print("\nHere are some study tips:")
        print("- Set specific goals for each study session.")
        print("- Take regular breaks to avoid burnout.")
        print("- Use active learning techniques like summarizing and teaching others.")
        print("- Create a conducive study environment free from distractions.")
        
    elif choice == '2':
        now = datetime.datetime.now()
        print(f"\nThe current time is: {now.strftime('%Y-%m-%d %H:%M:%S')}")
        
    elif choice == '3':
        print("\nAvailable Subjects:")

        subjects = list(flashcards_db.keys())
        for i, subj in enumerate(subjects, 1):
            print(f"{i}. {subj}")
            
        try:
            sub_choice = int(input(f"Choose a subject (1-{len(subjects)}): "))
            if 1 <= sub_choice <= len(subjects):
                chosen_subject = subjects[sub_choice - 1]
                print(f"\n--- {chosen_subject} Flashcards ---")
                
                
                questions = flashcards_db[chosen_subject]
                
                
                quiz_items = list(questions.items())
                random.shuffle(quiz_items)
                
                for question, answer in quiz_items:
                    print(f"\nQuestion: {question}")
                    input("Press Enter to see the answer...")
                    print(f"Answer: {answer}")
            else:
                print("Invalid subject choice.")
        except ValueError:
            print("Please enter a valid number.")
            
    elif choice == '4':
        print(f"Goodbye, {name}! Have a great day ahead.")
        break
    else:
        print("Invalid choice. Please select from 1 to 4.")