while True:
    print("\n1. Analyze Stock")
    print("2. Risk Calculator")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        ticker = input("Enter ticker: ")
        print(f"Analyzing {ticker}")

    elif choice == "2":
        print("Risk calculator coming soon")

    elif choice == "3":
        break
