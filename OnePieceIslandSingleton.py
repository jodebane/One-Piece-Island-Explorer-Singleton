###single class

class island():

    def __init__(self, name, sea, storyarc, government):
        self.name = name
        self.sea = sea
        self.storyarc = storyarc
        self.government = government

    def printinfo(self):
        print("ISLAND: " , self.name)
        print("SEA: ", self.sea)
        print("STORY ARC: ", self.storyarc)
        print("GOVERNMENT: ", self.government)

###defines the current island single object, which defaults to Dawn Island
currentisland = island("Dawn Island", "East Blue", "Romance Dawn", "Goa Kingdom")


###defines a main function so the current island's info will be printed

def mainfunc():
    while True:
        currentisland.printinfo()
        break
        

mainfunc()
