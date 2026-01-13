from tkinter import *

root = Tk()
root.title("Length Converter App")
root.geometry("400x400")

Label(root, text="Enter Password").pack()

entry = Entry(root, show="*")
entry.pack()

result = Label(root, text="", font=("Arial", 20, 'bold'))
result.pack()

def check_strength():
    length = len(entry.get())

    if length <= 5:
        result.config(text="Weak", fg="red")
    elif 6 <= length <= 8:
        result.config(text="Medium", fg="yellow")
    elif 9 <= length <= 12:
        result.config(text="Strong", fg="light green")
    else:
        result.config(text="Very Strong", fg="dark green")

Button(root, text="Check Strength",command=check_strength,bg="blue",fg="white").pack(pady=10)

root.mainloop()