from tkinter import *
import customtkinter
from PIL import Image

customtkinter.set_appearance_mode("dark") # Modes: system (default), light, dark
customtkinter.set_default_color_theme("dark-blue") # Themes: blue (default), dark-blue, green

# root = Tk()
root = customtkinter.CTk()

root.title("CustomTkinter Images")
# root.iconbitmap('images/image.ico')
root.geometry('400x200')

my_image = customtkinter.CTkImage(light_image=Image.open('images/image.png'), 
                                  dark_image=Image.open('images/image.png'), size=(400, 200))

my_label = customtkinter.CTkLabel(root, text='', image=my_image)
my_label.pack(pady=10)

root.mainloop()