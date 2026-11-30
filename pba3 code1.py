class Album:
    def __init__(self, album_name, singer_name, price, category):
        self.album_name = album_name
        self.singer_name = singer_name
        self.price = price
        self.category = category

    def display_details(self):
        print("\nAlbum Name:", self.album_name)
        print("Singer Name:", self.singer_name)
        print("Price:", self.price)
        print("Category:", self.category)

# Creating an object
album1 = Album("Shape of You", "Ed Sheeran", 500, "Gold")

# Displaying album details
album1.display_details()



output:Album Name: Shape of You
Singer Name: Ed Sheeran
Price: 500
Category: Gold