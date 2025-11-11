import json

def load_data():
    try:
        with open('watchlist.json','r') as file:
            data = json.load(file)
            #This converts json file into a python array
        return data
    except FileNotFoundError:
        return "File not found"

def show_menu():
    print( "--Movie Tracker__" \
    "\n1. View my watchlist\n2. Add a movie\n3. Mark a movie as watched\n4. Exit")
    return

def view_watchlist():
    list = load_data()
    movies = list['movies']
    if movies:
        print("There are ",len(movies)," movies in the list")
        for movie in movies:
            print(movie['title'])
            print("Status :","Watched" if movie['watched'] else "Didnt Watched")
    else:
        print("There isn't any movie in your list")
    return

def add_movie():
    movie_title=input("Enter the movie title : ")
    movie ={"title":movie_title
            ,"watched":False}
    list=load_data()
    
    list['movies'].append(movie)
    return list

def save_data(data):
    with open('watchlist.json','w') as file:
        json.dump(data,file)
        print("Movie added Successfully!")
    return

def mark_watched():
    view_watchlist()
    watched_movie = input("Enter The Name of the movie that you want to mark as read :")
    
    movies = load_data()['movies']
    for movie in movies:
        if movie['title']==watched_movie:
            movie['watched']=True
            print("Succeesfully Updated")
            save_data(list)
            return
    print("Movie not Found")
    return


while True:
    show_menu()
    try :
        choice = int(input("Enter the number for your choice :"))
        match choice:
            case 1:
                view_watchlist()
            case 2:
                save_data(add_movie())
            case 3:
                mark_watched()
            case 4:
                exit()
            case _:
                print("Invalid Input")
    except ValueError:
        print("PLEASE ENTER A NUMBER")
    
