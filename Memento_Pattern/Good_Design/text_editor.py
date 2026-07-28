from text_memento import TextMemento

class TextEditor:
    def __init__(self):
        self.__text = ""

    def write(self, text):
        self.__text = self.__text + text

    def get_text(self) -> str:
        return self.__text

    def save(self) -> TextMemento:
        return TextMemento(self.__text)

text_editor = TextEditor()
text_editor.write("Hello")
text_editor.write(" Workd")
