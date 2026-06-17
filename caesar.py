from tkinter import *

alphabet = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'] #alphabet for future use
bgcolor = "#7B5096" #color chosen for all backgrounds

def update(var, index, mode):
    #print ("Traced variable {}".format(tracer.get()))
    label.config(text=tracer.get())
    #here will be the code for changing the label when either entry or cipher wheel get changed

window = Tk() #instantiate an instance of a window
window.geometry("1420x840") #setting window size
window.title("Caesar Cipher Solver") #window title

tracer = StringVar()                #creating a variable that will hold the observer
tracer.trace_add('write', update)   #adding an observer to tracer, with a write setting and a reference to update function

icon = PhotoImage(file='CaesarCipher.PNG')
window.iconphoto(True, icon) #setting the icon for the program
#window.iconbitmap('CaesarCipher.ico')
window.config(background=bgcolor)

label = Label(window, 
              text="Caesar Cipher Solver",
              font=('Arial',20,'bold'), 
              fg = 'white', 
              bg = bgcolor,)
#label.place(x=100,y=100)
label.pack()

entry = Entry(window,
              font=('Arial',20,'bold'), 
              fg = 'white', 
              bg = bgcolor,
              textvariable=tracer)
entry.pack()

canvas = Canvas(window,
                height = 600,
                width = 600,
                bg = bgcolor)
canvas.create_oval(0,0,600,600, fill="beige", width=5, outline="black")
canvas.create_oval(100,100,500,500, fill="beige", width=5, outline="black")
canvas.create_oval(200,200,400,400, fill="beige", width=5, outline="black")
canvas.pack()




window.mainloop() #makes the window visible