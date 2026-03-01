import tkinter as tk

counter = 0

def increase():
    global counter
    counter += 1
    label.config(text=str(counter))

window = tk.Tk()
window.title("Counter")
window.geometry("200x150")

label = tk.Label(window, text="0", font=("Arial", 24))
label.pack(pady=10)

button = tk.Button(window, text="Нажми меня", command=increase)
button.pack()

window.mainloop()