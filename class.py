class twomet:
    def __init__(self):
        self.text = ""

    def getString(self):
        self.text = input()
        
    def printString(self):
        print(self.text.upper())
    
word = twomet()
word.getString()
word.printString()