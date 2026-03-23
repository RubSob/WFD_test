import random

#Song
class Song:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year

    def display_info(self):
        print("Title:", self.title, "Artist:", self.artist_name, "Year:", self.year)


#Album
class Album:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year
        self.songs = []

    def add_song(self, title, year):
        song = Song(title, self.artist_name, year)
        self.songs.append(song)

    def display_info(self):
        print(self.title, self.artist_name, self.year)
        for song in self.songs:
            print(song.title)


#Artist
class Artist:
    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        self.albums = []
        self.songs = []

    def add_album(self, album):
        self.albums.append(album)

    def add_song(self, song):
        self.songs.append(song)

    def display_info(self):
        print(self.name, self.dob, self.country)
        print("Albums:")
        for album in self.albums:
            print(album.title)
        print("Songs:")
        for song in self.songs:
            print(song.title)


#Playlist
class Playlist:
    def __init__(self, title):
        self.title = title
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def print_all_song(self):
        for song in self.songs:
            print(song.title)

    def sort_playlist(self, order='ASC'):
        if order == 'ASC':
            self.songs.sort(key=lambda x: x.title)
        else:
            self.songs.sort(key=lambda x: x.title, reverse=True)

    def shuffle_playlist(self):
        random.shuffle(self.songs)


#artist
artist = Artist("Taylor Swift", "01/05/1985", "america")

#album
album = Album("1989", "Taylor Swift", 2010)

#songs to album
album.add_song("Blank Space", 2010)
album.add_song("Style", 2011)

#songs
s1 = Song("Shake It Off", "Taylor Swift", 2012)
s2 = Song("Wildest Dreams", "Taylor Swift", 2013)
s3 = Song("London Boy", "Taylor Swift", 2014)

artist.add_album(album)
artist.add_song(s1)
artist.add_song(s2)
artist.add_song(s3)

#playlist
playlist = Playlist("My Playlist")

#songs to playlist
for song in album.songs:
    playlist.add_song(song)

playlist.add_song(s1)
playlist.add_song(s2)
playlist.add_song(s3)

#print

print("")
artist.display_info()

print("")
album.display_info()

print("\nPlaylist:")
playlist.print_all_song()

print("\nSorted:")
playlist.sort_playlist('ASC')
playlist.print_all_song()

print("\nShuffled:")
playlist.shuffle_playlist()
playlist.print_all_song()