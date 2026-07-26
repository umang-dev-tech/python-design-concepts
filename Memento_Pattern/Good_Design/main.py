

from text_editor import TextEditor
from text_memento import TextMemento
from history import History



te = TextEditor()
h = History()
te.write("Hello")
te.write(" world")
h.save_state(te.save())
h.save_state(te.save())
h.get_history()


    