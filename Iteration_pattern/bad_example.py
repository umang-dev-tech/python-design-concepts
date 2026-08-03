from typing import List

class Song:
    def __init__(self, title: str):
        self.__title: str = title

    def get_title(self):
        return self.__title


class PlayList:
    def __init__(self):
        self.__playlist: List[Song] = []

    def add_song(self, song: Song):
        self.__playlist.append(song)

    def get_playlist(self):
        return self.__playlist


play_list = PlayList()
play_list.add_song(Song("Song1"))
play_list.add_song(Song("Song2"))
play_list.add_song(Song("Song3"))
play_list.add_song(Song("Song4"))

for i in range(len(play_list.get_playlist())):
    print(play_list.get_playlist()[i].get_title())