from tkinter import *
window  = Tk()
window.title("Event Handler")
window.geometry("100x100")
def handle_Keypress(event):
    print(event.char)
window.bind("<Key>", handle_Keypress)
def handle_click(event):
    print("\nThe Button was clicked!")
button = Button(text = "Click me!")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()
