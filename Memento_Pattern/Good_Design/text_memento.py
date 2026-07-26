class TextMemento:
    def __init__(self, text):
        self.__save_text = text

    def get_save_data(self):
        return self.__save_text