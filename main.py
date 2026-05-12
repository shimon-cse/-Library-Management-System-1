# main.py
import logic

def main():
    print("==* Welcome to the Terminal Library *==")
    while True:
        print("\n1. View All Books")
        print("2. Borrow a Book")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ")
        
        if choice == "2":
            b_id = input("Enter Book ID to borrow: ")
            result = logic.borrow_book(b_id)
            print(result)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Feature coming soon or Invalid choice!")

if __name__ == "__main__":
    main()