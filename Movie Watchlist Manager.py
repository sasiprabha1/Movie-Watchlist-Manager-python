watchlist = []
watched = []

while True:
    print("\n---- Movie Watchlist Manager ----")
    print("1. Add Movie")
    print("2. View Watchlist")
    print("3. Mark Movie as Watched")
    print("4. Remove Movie")
    print("5. Movies Left to Watch")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        movie = input("Enter movie name: ")
        watchlist.append(movie)
        print("Movie added to watchlist!")

    elif choice == 2:
        if len(watchlist) == 0:
            print("Watchlist is empty")
        else:
            print("\nYour Watchlist:")
            for i in range(len(watchlist)):
                print(i+1, ".", watchlist[i])

    elif choice == 3:
        movie = input("Enter movie name you watched: ")
        if movie in watchlist:
            watchlist.remove(movie)
            watched.append(movie)
            print("Movie marked as watched!")
        else:
            print("Movie not found in watchlist")

    elif choice == 4:
        movie = input("Enter movie name to remove: ")
        if movie in watchlist:
            watchlist.remove(movie)
            print("Movie removed")
        else:
            print("Movie not found")

    elif choice == 5:
        print("Movies left to watch:", len(watchlist))

    elif choice == 6:
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
