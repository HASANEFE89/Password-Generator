from generator import generate_password





def ask_yes_no(question):

    
    while True:
        answer = input(question + " (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):

            return False
        
        else:
            print("Please enter 'y' or 'n'.")


def ask_length():
    

    while True:
        try:
            length = int(input("How long should the password be? (8-64): ").strip())
            if 8 <= length <= 64:
                return length
            else:
                print("Please enter a number between 8 and 64.")

        except ValueError:

            print("That doesn't look like a number. Try again.")




def main():
    print("=" * 40)
    print("       🔐 Password Generator")
    print("=" * 40)

    
    length = ask_length()
    use_digits = ask_yes_no("Include numbers?")
    use_symbols = ask_yes_no("Include symbols?")

    



    password = generate_password(
        length=length,
        use_digits=use_digits,
        use_symbols=use_symbols,
    )

    print("\n✅ Your password is:")
    print(f"   {password}\n")





if __name__ == "__main__":
    main()