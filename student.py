'''The code'''
'''Display a menu with the following options:'''


def display_menu():
    print("\n menu")
    print('1.Add a Score')
    print('2.Show add the scores')
    print('3.calculate the average score')
    print('4.Show the highest and lowest score')
    print('5.Exit')


'''When entering a new score, 
the program should validate that the input is between 0 and 100 only. If not, it should show an error message.'''


def add_score(scores):
    try:
        score = int(input("Enter a score from 0 to 100: "))
        if 0 <= score <= 100:
            scores.append(score)
            print(f"Score {score} added successfully.")
        else:
            print("Enter a valid score from 0 to 100.")
    except ValueError:
        print("Enter a number from 0 to 100.")


def show_scores(scores):
    if scores:
        print(" All Scores:")
        for i, score in enumerate(scores, start=1):
            print(f"{i}. Score: {score}")
    else:
        print(" No scores available yet.")


def calculate_average(scores):
    if scores:
        average = sum(scores) / len(scores)
        print(f" Average Score: {average:.2f}")
    else:
        print("No scores to calculate average.")


def show_high_low(scores):
    if scores:
        print(f" Highest Score: {max(scores)}")
        print(f" Lowest Score: {min(scores)}")
    else:
        print(" No scores to analyze.")


'''The program should use a while loop to keep showing the menu until the user chooses to exit.'''
'''Use a list to store all the scores.'''
'''Use if, elif, and else statements to handle the menu choices and program logic.'''


def main():
    scores = []
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_score(scores)
        elif choice == "2":
            show_scores(scores)
        elif choice == "3":
            calculate_average(scores)
        elif choice == "4":
            show_high_low(scores)
        elif choice == "5":
            print(" Exiting the program. Goodbye!")
            break
        else:
            print('Invalid choice. Please enter a number from 1 to 100')

    '''Run the progtam'''


main()

