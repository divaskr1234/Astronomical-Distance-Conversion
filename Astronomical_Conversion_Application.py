
import numpy as np
import astropy.units as apu
import tkinter as tk


define_units = {
    "Meters (m)": apu.m,
    "Kilometers (km)": apu.km,
    "Parsecs (pc)": apu.pc,
    "Kiloparsecs (kpc)": apu.kpc,
    "Megaparsecs (Mpc)": apu.Mpc,
    "Light Years (lyr)": apu.lyr,
    "Astronomical Units (au)": apu.au
    }


# this function is to get the user input, read it and match the correct unit to what the user has picked, convert it via the button, and then spit out the output in the desired units


# NOTE: planning to change this to be an all rounder function to where i can just pick between the different conversions rather than 
#       having multiple lines of boxes for each different conversion (Mass, Luminosity)
def Distance_Units():
    try:
        input_block = float(user_input.get())   # convert to a float so python can read this and use numbers for calculations
        from_unit = input_var.get()             # gathers the info of which is the chosen input variable
        to_unit = output_var.get()              # gathers the info of which is the chosen output variable
        from_astropy = define_units[from_unit]  # matches the unit to the from_unit variable
        to_astropy = define_units[to_unit]
        
        # convert the units and do calculations
        init_val = input_block * from_astropy   # the initial value which is the input of the person multiplied by the chosen conversion units
        final_val = init_val.to(to_astropy)     # astrophy function .to() automatically converts into the chosen output units

        user_output.config(text=f'{final_val.value:.5e}')  # makes sure to change the value in the output box to a new value when updated

    except ValueError:
        user_output.config(text='Invalid Entry')     # if there is nothing in the input (which returns a value error), it will show invalid entry

#def Mass_Units():
#    try:
#        input_block = float(user_input.get())


# --------------------------------------------------------------------------------------------------------------------- #

root = tk.Tk()                                          # initializes the window to be created
root.title("Conversion Table Application")              # gives a title to the window
root.geometry("800x300")                                # size of the window that is opened

# Frame code #

tk.Label(text="Distance Units", font='Arial').pack(side='top')

left_frame = tk.Frame(root)                             # this creates a frame that can group widgets that use the called frames
left_frame.pack(side='left', pady=20)

right_frame = tk.Frame(root)
right_frame.pack(side='right', pady=20)

# User Input code #

user_input = tk.Entry(left_frame, text='0.0', width=20, bg='white')
user_input.pack(side='left', padx=20)
input_var = tk.StringVar(root)
input_var.set("Meters (m)")
menu_input = tk.OptionMenu(left_frame, input_var, *define_units.keys())             # the asterisk unpacks the units defined above to be used in the option menu as individual options
menu_input.config(width=20)
menu_input.pack(side='left')

# Conversion Button: #

conversion_button = tk.Button(root, text='Convert', width=10, bg='white', command=Distance_Units, font=('Arial', 10, 'bold'))
conversion_button.pack(side='left', expand=True, padx=10)

# Output code after conversion #

user_output = tk.Label(right_frame, text='0.0', width=20, anchor='w', bg='white', )
user_output.pack(side='left', padx=20)
output_var = tk.StringVar(root)
output_var.set('Kilometers (km)')
menu_output = tk.OptionMenu(right_frame, output_var, *define_units.keys())
menu_output.config(width=20)
menu_output.pack(side='left')

root.mainloop()








