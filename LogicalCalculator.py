import tkinter as tk
from tkinter import ttk

def calculate_logic(event):
    # Get the selected operator from the combobox
    operator = operator_var.get()
    # Get the binary input from the first entry field
    input1 = input1_entry.get()
    # Get the binary input from the second entry field
    input2 = input2_entry.get()

    if operator == "AND":
        result = int(input1, 2) & int(input2, 2)
    elif operator == "OR":
        result = int(input1, 2) | int(input2, 2)
    elif operator == "NOT":
        result = ~int(input1, 2)

    result_label.config(text=f"Result: {bin(result)[2:]:>08}")

# Create the main window
root = tk.Tk()
root.title("Logical Operator Calculator")

window_width = 900
window_height = 800
# get the screen dimension
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# find the center point
center_x = int(screen_width/2 - window_width / 2)
center_y = int(screen_height/2 - window_height / 2)

# set the position of the window to the center of the screen
root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')

root.configure(background="lightgray")
#root.minsize(600,300)
#root.maxsize(700,100)

text_Label=tk.Label(root,text="THIS SOLVES LOGICAL AND, OR, NOT",fg="blue")
text_Label.pack()

text_Label1=tk.Label(root,text="THIS TAKES THE BINARY INPUT 01",fg="purple")
text_Label1.pack()

# Create a PhotoImage object for the image
image1 = tk.PhotoImage(file="BinaryNumber(4).png")
image1=image1.subsample(2,2)
# Create a Label widget to display the image
image_label1 = tk.Label(root, image=image1)
image_label1.pack()

# Create input widgets
input1_label = ttk.Label(root, text="Input 1 (binary):")
input1_label.pack()
input1_entry = ttk.Entry(root)
input1_entry.pack()

text_Label2=tk.Label(root,text="THIS TAKES THE BINARY INPUT 02",fg="purple")
text_Label2.pack()

image2 = tk.PhotoImage(file="BinaryCode.png")
image2 = image2.subsample(2, 2)  # Adjusted image size
image_label2 = tk.Label(root, image=image2)
image_label2.pack()

input2_label = ttk.Label(root, text="Input 2 (binary):")
input2_label.pack()
input2_entry = ttk.Entry(root)
input2_entry.pack()

text_Label2=tk.Label(root,text="HERE SELECT (AND, OR, NOT) LOGICAL OPERATOR TO PERFORM OPERATION",fg="purple")
text_Label2.pack()

image3 = tk.PhotoImage(file="LogicalCalculator.png")
image3 = image3.subsample(2, 2)  # Adjusted image size
image_label3 = tk.Label(root, image=image3)
image_label3.pack()


text_Label3=tk.Label(root,text="{IF TYPING THEN TYPE IN UPPERCASE ONLY}",fg="green")
text_Label3.pack()

operator_label = ttk.Label(root, text="Select Operator:")
operator_label.pack()
operator_var = tk.StringVar()
operator_combobox = ttk.Combobox(root, textvariable=operator_var, values=["AND", "OR", "NOT"])
operator_combobox.pack()

text_Label4=tk.Label(root,text="PRESS CALCULATE TO EXECUTE AND GET THE ANSWER",fg="purple")
text_Label4.pack()

calculate_button = ttk.Button(root, text="Calculate")
calculate_button.pack()

# Display result
result_label = ttk.Label(root, text="", font=("Helvetica", 14))
result_label.pack()

# Bind calculate function to button click
calculate_button.bind("<Button-1>", calculate_logic)

# Start the main loop
root.mainloop()