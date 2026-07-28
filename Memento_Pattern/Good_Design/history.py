from text_memento import TextMemento
from typing import List



class History:
    def __init__(self):
        self.__history:List[TextMemento] = []

    def save_state(self, tm: TextMemento):
        self.__history.append(tm)

    def get_history(self):
        for i in range(len(self.__history)):
            print(f"{i} = {self.__history[i].get_save_data()}")
