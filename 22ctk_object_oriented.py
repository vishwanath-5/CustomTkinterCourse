from tkinter import *
import customtkinter

# Set the theme and color options
customtkinter.set_appearance_mode("dark") # Modes: system (default), light, dark
customtkinter.set_default_color_theme("dark-blue") # Themes: blue (default), dark-blue, green


# # root = Tk()
# root = customtkinter.CTk()

# root.title("Object Oriented CustomTkinter")
# # root.iconbitmap('images/image.ico')
# root.geometry('700x450')

# def clear():
#     my_text.delete(0.0, END)

# my_text = customtkinter.CTkTextbox(root, width=600, height=300)
# my_text.pack(pady=20)

# my_button = customtkinter.CTkButton(root, text="Clear Box", command=clear)
# my_button.pack(pady=20)

# root.mainloop()


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # root = customtkinter.CTk()

        self.title("Object Oriented CustomTkinter")
        # root.iconbitmap('images/image.ico')
        self.geometry('700x450')

        #Text Box
        self.my_text = customtkinter.CTkTextbox(self, width=600, height=300)
        self.my_text.pack(pady=20)

        self.my_button = customtkinter.CTkButton(self, text="Clear Box", command=self.clear)
        self.my_button.pack(pady=20)

    def clear(self):
        self.my_text.delete(0.0, END)

# Define app and Create our app's mainloop
app = App()
app.mainloop()
