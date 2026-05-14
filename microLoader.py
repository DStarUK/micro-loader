#python selector for build using tkinter
#copies whichever hex is selected
#TODO: restructure as a class, to make the async actually work

import os, time
from tkinter import *
from platform import system
#draw a grid
#create a scrolling menu where you can select the hex
#if there's a corresponding .data file, read it

def populateList():
    #check the current directory for hex files, store all the names in a list
    items = str(os.popen("ls *.hex").read()).split("\n")
    del items[-1]
    for i,item in enumerate(items):
        items[i]=item.removesuffix(".hex")
    return items

def initWin():
    main = Tk()
    #create the window with the correct sizes for everything
    main.title('micro:bit Hex Loader')
    #get screen size and become a fraction of that
    width = main.winfo_screenwidth()
    height = main.winfo_screenheight()
    main.geometry(str(int(width/4)) + "x" + str(int(height/2)))
    return main

def initBox(main):
    #create the listbox on the left 
    lb = Listbox(main, font=("Consolas", 15))
    items =  populateList()
    for i,item in enumerate(items):
        lb.insert(i,item)

    lbScroll = Scrollbar(main)
    lb.config(yscrollcommand = lbScroll.set)
    lbScroll.config(command = lb.yview)

    lb.pack(side=LEFT, fill=BOTH)
    lbScroll.pack(side=RIGHT, fill=BOTH)
    return lb, items

def initText(main):
    #read .metadata files
    metadata = Text(main)
    metadata.pack()
    metadata.insert(END, "testtext")
    return metadata

def getMetadata(name):
    cmd = "cat " + name + ".metadata 2>/dev/null"
    result = str(os.popen(cmd).read())
    if result:
        return result
    return "No metadata file"

def updateText(main,lb,text):
    #there has to be a better way to do this
	try:
		selected = lb.curselection()[0]
		text.config(state=NORMAL)
		text.delete("1.0","end")
		text.insert(END, getMetadata(items[selected]))
	except IndexError:
		pass
	text.config(state=DISABLED)

def onButton(lb):
    #TODO: properly detect where Micro:Bit is mounted
    #rather than just assuming and hoping the CLI catches errors
    print("onButton() called") 
    try:
        selected = items[lb.curselection()[0]] + ".hex"
        text.config(state=NORMAL)
        text.delete("1.0","end")
        text.insert(END, ("Now loading: " + selected))
	#linux / OSX
        if os.name == "posix":
	        os.system("cp " + selected + " /media/$USER/MICROBIT")
	#windows
        elif os.name == "nt":
                os.system("cp " + selected + "D:/")
    except IndexError:
        text.config(state=NORMAL)
        text.delete("1.0","end")
        text.insert(END, "ERROR: no .hex file selected")

main = initWin()
lb, items = initBox(main)
text = initText(main)
button = Button(main, text='Load', width=20, command=lambda: onButton(lb))
button.pack()

#when we quit, tkinter throws an error no matter what
#TODO: quit correctly and without errors
while True:
    updateText(main,lb,text)
    main.update_idletasks()
    main.update()
