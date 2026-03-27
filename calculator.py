import tkinter as tk # Import the tkinter library for creating the Graphical User Interface (GUI)

# --- SKILL: FUNCTIONS ---
# These functions define the core logic of our calculator.
# They take two numbers (x and y) as input and return the result.
# We keep them separate from the GUI code to keep things organized!

def add(x, y):
    """Adds two numbers together."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers together."""
    return x * y

def divide(x, y):
    """Divides the first number by the second. Includes a safety check for dividing by zero."""
    if y == 0:
        return "Error! Division by zero." # Prevents the program from crashing if someone divides by 0
    return x / y

# --- UPGRADE: ADD GUI USING TKINTER ---
class CalculatorApp:
    def __init__(self, root):
        # 'root' is the main window of our application
        self.root = root
        self.root.title("Calculator App") # Sets the title at the top of the window
        self.root.geometry("320x420") # Sets the width x height of the window in pixels
        self.root.config(bg="#f0f0f0") # Sets the background color to a light gray
        self.root.resizable(False, False) # Prevents the user from resizing the window to keep the layout neat
        
        # Variables to keep track of the user's input and mathematical operations
        self.current_input = "" # Stores the numbers the user is currently typing
        self.first_operand = None # Stores the first number before an operation (+, -, *, /) is pressed
        self.operation = None # Stores the operation the user wants to perform (+, -, *, etc.)
        
        # --- DISPLAY SCREEN ---
        # This is where the numbers and results will show up.
        self.display_var = tk.StringVar() # A special tkinter variable that automatically updates the label when changed
        self.display_var.set("0") # Set the initial screen value to "0"
        
        # Create a frame (a container) to hold our display screen
        display_frame = tk.Frame(root, bg="#f0f0f0")
        display_frame.pack(pady=20, padx=20, fill="both")
        
        # Create the actual text label for the display screen
        display_label = tk.Label(display_frame, textvariable=self.display_var, font=('Helvetica', 28, 'bold'), 
                                 bg='white', fg='black', anchor='e', padx=10, relief="sunken", bd=2)
        display_label.pack(fill='x')
        
        # --- BUTTONS FRAME ---
        # Create another frame to hold all the calculator buttons
        buttons_frame = tk.Frame(root, bg="#f0f0f0")
        buttons_frame.pack()
        
        # A list containing the layout of all our buttons. 
        # Each item is a tuple: (Button Text, Row Number, Column Number)
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]
        
        # --- SKILL: LOOPS ---
        # Instead of writing the code to create 16 buttons one by one, 
        # we use a 'for' loop to dynamically create them based on the layout list above.
        for (text, row, col) in buttons:
            btn_color = "#e0e0e0" # Default light gray color for number buttons
            text_color = "black"
            
            # Change colors based on what kind of button it is
            if text in ['/', '*', '-', '+', '=']:
                btn_color = "#ff9800" # Orange for math operations
                text_color = "white"
            elif text == 'C':
                btn_color = "#f44336" # Red for the clear button
                text_color = "white"

            # Create the button and place it on the grid
            # The 'command' tells the button what to do when clicked. We link it to our 'on_button_click' method.
            btn = tk.Button(buttons_frame, text=text, font=('Helvetica', 16, 'bold'), width=5, height=2,
                            bg=btn_color, fg=text_color, activebackground="#d0d0d0", relief="raised", bd=2,
                            command=lambda t=text: self.on_button_click(t))
            btn.grid(row=row, column=col, padx=4, pady=4) # Places the button at its specific (row, column) coordinate
            
    # --- SKILL: USER INPUT ---
    # This method is called every time a button is clicked. 
    # It takes the character 'char' (like '7', '+', '=') that was on the clicked button.
    def on_button_click(self, char):
        # 1. If the user clicks a number...
        if char in '0123456789':
            # If the screen just shows 0 or an error, replace it completely with the new number
            if self.current_input == "0" or self.current_input.startswith("Error"):
                self.current_input = char
            else:
                # Otherwise, append it (e.g., if '5' is there and user clicks '2', it becomes '52')
                self.current_input += char
            self.display_var.set(self.current_input) # Update the display screen
            
        # 2. If the user clicks a math operation (+, -, *, /)...
        elif char in ['+', '-', '*', '/']:
            # Make sure there is actually a number typed in before doing math
            if self.current_input and not self.current_input.startswith("Error"):
                self.first_operand = float(self.current_input) # Save the first number
                self.operation = char # Save the math operation
                self.current_input = "" # Clear the input so they can type the second number
                
        # 3. If the user clicks the equals sign ('=')...
        elif char == '=':
            # We only calculate if we have both a first number and a second number
            if self.first_operand is not None and self.current_input:
                second_operand = float(self.current_input) # Get the second number from the screen
                result = 0
                
                # Check which math operation we saved earlier and call our custom functions
                if self.operation == '+':
                    result = add(self.first_operand, second_operand)
                elif self.operation == '-':
                    result = subtract(self.first_operand, second_operand)
                elif self.operation == '*':
                    result = multiply(self.first_operand, second_operand)
                elif self.operation == '/':
                    result = divide(self.first_operand, second_operand)
                
                # Format the final result for display
                if isinstance(result, str): # Handle the division by zero error string
                    self.current_input = result
                else:
                    # If it's a whole number (like 5.0), remove the decimal (so it shows as just '5')
                    if float(result).is_integer():
                        result = int(result)
                    self.current_input = str(result)
                
                self.display_var.set(self.current_input) # Show the result on the screen
                
                # Reset these variables so the user can start a new calculation
                self.first_operand = None
                self.operation = None
                
        # 4. If the user clicks the 'Clear' (C) button...
        elif char == 'C':
            self.current_input = "" # Wipe out everything typed so far
            self.first_operand = None 
            self.operation = None
            self.display_var.set("0") # Reset display screen back to 0

# This is the starting point of our application. It runs when you execute the script.
if __name__ == "__main__":
    root = tk.Tk() # Create the main backend window 
    app = CalculatorApp(root) # Build our calculator GUI inside the window
    
    # The Tkinter mainloop is a continuous loop that runs endlessly, 
    # listening for 'events' like button clicks or window resizing.
    # Without this loop, the window would just appear and instantly close!
    root.mainloop()
