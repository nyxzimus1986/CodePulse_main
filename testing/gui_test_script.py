from tkinter import Tk, Label, Button, Entry

def main():
    # Create the main window
    root = Tk()
    root.title(" IS SsssPARTA")
    root.geometry("300x200")  # Set window size

    # Create and pack the hello world label
    label_text = "Hellllllo"
    label = Label(root, text=label_text, font=("Helvetica", 16))
    label.pack(pady=10)

    # Create an entry widget to modify the label text
    entry = Entry(root, font=("Helvetica", 12))
    entry.pack(pady=5)

    def update_label():
        label.config(text=entry.get())

    # Create and pack an update button
    update_button = Button(root, text="Update Text", command=update_label)
    update_button.pack(pady=5)

    # Create and pack a quit button
    quit_button = Button(root, text="Quit", command=root.quit)
    quit_button.pack(pady=5)

    # Start the GUI event loop
    root.mainloop()

if __name__ == "__main__":
    main()
