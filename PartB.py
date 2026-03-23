import unittest
from PartA import Song, Album, Artist, Playlist


class TestMusic(unittest.TestCase):

    #Instance
    def test_song_instance(self):
        s = Song("A", "B", 2000)
        self.assertTrue(isinstance(s, Song))

    def test_album_instance(self):
        a = Album("A", "B", 2000)
        self.assertTrue(isinstance(a, Album))

    def test_artist_instance(self):
        ar = Artist("A", "B", "C")
        self.assertTrue(isinstance(ar, Artist))

    def test_playlist_instance(self):
        p = Playlist("Test")
        self.assertTrue(isinstance(p, Playlist))


    #not Instance  
    def test_not_song(self):
        a = Album("A", "B", 2000)
        self.assertFalse(isinstance(a, Song))

    def test_not_album(self):
        s = Song("A", "B", 2000)
        self.assertFalse(isinstance(s, Album))

    def test_not_artist(self):
        p = Playlist("Test")
        self.assertFalse(isinstance(p, Artist))

    def test_not_playlist(self):
        ar = Artist("A", "B", "C")
        self.assertFalse(isinstance(ar, Playlist))


    #Identical  
    def test_same_object(self):
        s1 = Song("A", "B", 2000)
        s2 = s1
        self.assertTrue(s1 is s2)

    def test_different_object(self):
        s1 = Song("A", "B", 2000)
        s2 = Song("A", "B", 2000)
        self.assertFalse(s1 is s2)


    #adding song and album  
    def test_album_add_song(self):
        album = Album("A", "B", 2000)
        album.add_song("Song1", 2000)
        self.assertEqual(len(album.songs), 1)

    def test_artist_add_song(self):
        artist = Artist("A", "B", "C")
        s = Song("Song", "A", 2000)
        artist.add_song(s)
        self.assertEqual(len(artist.songs), 1)

    def test_artist_add_album(self):
        artist = Artist("A", "B", "C")
        album = Album("Album", "A", 2000)
        artist.add_album(album)
        self.assertEqual(len(artist.albums), 1)

    def test_album_song_name(self):
        album = Album("A", "B", 2000)
        album.add_song("Song1", 2000)
        self.assertEqual(album.songs[0].title, "Song1")


    #Playlist  
    def test_sort_asc(self):
        p = Playlist("Test")
        p.add_song(Song("B", "A", 2000))
        p.add_song(Song("A", "A", 2000))

        p.sort_playlist('ASC')
        self.assertEqual(p.songs[0].title, "A")

    def test_sort_des(self):
        p = Playlist("Test")
        p.add_song(Song("A", "A", 2000))
        p.add_song(Song("B", "A", 2000))

        p.sort_playlist('DES')
        self.assertEqual(p.songs[0].title, "B")

    def test_shuffle(self):
        p = Playlist("Test")
        p.add_song(Song("A", "A", 2000))
        p.add_song(Song("B", "A", 2000))

        before = len(p.songs)
        p.shuffle_playlist()
        after = len(p.songs)

        self.assertEqual(before, after)


if __name__ == '__main__':
    unittest.main()