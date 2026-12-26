from tkinter import *
import customtkinter

# Set the theme and color options
customtkinter.set_appearance_mode("dark") # Modes: system (default), light, dark
customtkinter.set_default_color_theme("dark-blue") # Themes: blue (default), dark-blue, green

# root = Tk()
root = customtkinter.CTk()

root.title("CustomTkinter Widget Animations")
# root.iconbitmap('images/image.ico')
root.geometry('700x450')

global my_y
my_y = 450/2 + 350

def up():
    global my_y
    if my_y>=195:
        my_y-=20
        my_text.place(x=700/2, y=my_y, anchor='center')
        up_button.configure(text=my_y)
        root.after(5, up)

def down():
    global my_y
    if my_y<=550:
        my_y+=20
        my_text.place(x=700/2, y=my_y, anchor='center')
        up_button.configure(text=my_y)
        root.after(5, down)
    

# Frame
my_frame = customtkinter.CTkFrame(root)
my_frame.pack(pady=20)

# Buttons
up_button = customtkinter.CTkButton(my_frame, text="Up", command=up)
up_button.grid(row=0, column=0, padx=10)

down_button = customtkinter.CTkButton(my_frame, text="Down", command=down)
down_button.grid(row=0, column=1, padx=10)

# Text Box
my_text = customtkinter.CTkTextbox(root, width=400, height=200)
my_text.place(x=700/2, y=my_y, anchor='center')

# # Frame
# my_text = customtkinter.CTkFrame(root, width=400, height=200, fg_color='white')
# my_text.place(x=700/2, y=my_y, anchor='center')

# some_text = customtkinter.CTkLabel(my_text, text="HELLO WORLD!", font=("Helvetica", 24))
# some_text.pack(pady=40)

root.mainloop()