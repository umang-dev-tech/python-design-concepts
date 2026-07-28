#!/usr/bin/python3

class TextEditor:
    def __init__(self):
        self.__text__ = ""

    def write(self, text):
        self.__text__ = self.__text__ + text

    def get_text(self):
        return self.__text__


text_editor = TextEditor()
text_editor.write("Hello")
text_editor.write(" Workd")
print(text_editor.get_text())