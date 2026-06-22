#Python chat bot 
#thsi is troll program printing "QUAK" as solution for anything
#idea is just to make imput selection 
import asyncio

from ollama import AsyncClient

import sys
import json
import urllib.request
#have to check how exactly to import AI ollama in to this api but shoul i need something like this as well liek on GitHub
from Ollama input generate
from PyQt5.QtWidgets import (QWidget, QApplication, QLabel, QVBoxLayout, QLineEdit, 
                             QPushButton, QHBoxLayout,QButtonGroup, QTextEdit)
#from PyQt5.QtCore import QThread, pyqtSignal

#class OllamaWorker(QThread):
#    finished=pyqtSignal(str)
#    error=pyqtSignal(str)
#
#    def __init__(self,user_text, model="llama 3.2"):
#        super().__init__()
#        self.user_imput=user_text
#        self.version=model

#    def run(self):
#        try:
#            response= chat(
#                model=self.version,
#                messages=[{"role": "user", "content": self.user_imput}],
#            )
#            answer=response["mesage"]["content"]
#        except Exception as e:
#            self.finished.emit(str(e))

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "llama3.2"  # must match: ollama list


#main class
class Chatduck (QWidget):
    def __init__ (self):
        super().__init__()
        self.setMaximumSize(800, 600)
        self.title=QLabel("Best chat helper, solution to any problem")
        self.text_imputer=QTextEdit()
        self.text_imputer.setReadOnly(True)
        self.text_imputer.setPlaceholderText(" QUAK")
        self.your_bs=QLineEdit(self)
        self.submit=QPushButton("submit your problem")
        self.duck=QLabel("QUAK!", self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Chat QUAK helper")
        vbox=QVBoxLayout()

        vbox.addWidget(self.title)
        vbox.addWidget(self.text_imputer)
        vbox.addWidget(self.your_bs)
        vbox.addWidget(self.submit)
        vbox.addWidget(self.duck)

        self.setLayout(vbox)


#add CCS design after when you get clear idea how this could look like

#function to check types and memory of a inported text/number/topic
    def class_type(self):
        return self.your_bs.text().strip() !=""

#thsi is to implement AI in to program via api and run it
    def get_lama(self):
       """Call local Ollama HTTP API (no pip ollama package needed)."""
       body=json.dumps({
           "model":MODEL,
           "messages":self.text_prompt,
           "stream": False,
       }).encode("utf-8")

       req=urllib.request.Request(
           OLLAMA_URL,
           data=body,
           headers={"content-Type": "application/json"},
           method="post",
       )

       with urllib.request.urlopen(req, timeout=300) as resp:
           data=json.loads(resp.read().decode("utf-8"))
           return data ["message"]["content"]

#funcion for text prompt
    def text_prompt(self):
        return [{"role": "user", "content": self.your_bs.text().strip()}]
    
    def on_submit(self):
        if not self.class_type():
            self.duck.setText("Type somethign first!")
            return
        
        self.duck.setText("Thinking...")
        self.submit.setEnabled(False)
        try:
            answer = self.get_lama()
            self.text_imputer.setPlainText(answer)
            self.duck.setText("QUAK!")
            self.your_bs.clear()
        except Exception as e:
            self.text_imputer.setPlainText(f"Error: {e}\n\nIs Ollama running? Try: ollama serve")
            self.duck.setText("Oops!")
        finally:
            self.submit.setEnabled(True)       




if __name__=="__main__":
    app=QApplication(sys.argv)
    Duckbot=Chatduck()
    Duckbot.show()
    sys.exit(app.exec_())