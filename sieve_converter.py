import customtkinter as ctk
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#three industry standard sieve size units are used in this program: MESH, MICRON, MILLIMETER
mesh = [3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 100, 120, 140, 170, 200, 230, 270, 325, 400]
micron = [6730, 4760, 4000, 3360, 2830, 2380, 2000, 1680, 1410, 1190, 1000, 841, 707, 595, 500, 400, 354, 297, 250, 210, 177, 149, 125, 105, 88, 74, 63, 53, 44, 37]
milimeter = [6.73, 4.76, 4, 3.36, 2.83, 2.38, 2, 1.68, 1.41, 1.19, 1, 0.841, 0.707, 0.595, 0.5, 0.4, 0.354, 0.297, 0.25, 0.21, 0.177, 0.149, 0.125, 0.105, 0.088, 0.074, 0.063, 0.053, 0.044, 0.037]

#validation of the entries and dropdowns, this function checks if the user has selected valid units and entered a sieve size. If both conditions are met, the convert button is enabled; otherwise, it remains disabled.
def dd_entries_validation(event=None):

    dropdown_validation = from_unit1.get().strip() != "UNITS:" and to_unit1.get().strip() != "UNITS:"
    entry_validation = (sieve_size.get().strip())

    if dropdown_validation and entry_validation:
        button.configure(state="normal")

    else:
        button.configure(state="disabled")

#validation of the dropdowns, this function is called whenever a dropdown selection is made. It triggers the validation function to check if both dropdowns have valid selections and if the entry field has a value. If all conditions are met, the convert button is enabled; otherwise, it remains disabled.
def dropdownindicator(choice):
    dd_entries_validation()

#This function performs the actual conversion based on the selected units and the entered sieve size. It handles various conversion scenarios between MESH, MICRON, and MILLIMETER units. If the input is invalid or an error occurs during conversion, it sets an appropriate error message in the Result variable.
def sifterunit():
    try:
        sieve_size1 = float(sieve_size.get())
        Value1_selected = from_unit1.get()
        Value2_selected = to_unit1.get()

        if sieve_size1<=0:
            Result.set("VALUE ERROR!")


        elif Value1_selected == Value2_selected:
            Result.set(f"{sieve_size1:g}")

        elif Value1_selected == "MESH" and Value2_selected == "MICRON":
            idx = mesh.index(int(sieve_size1))
            Result.set(micron[idx])

        elif Value1_selected == "MESH" and Value2_selected == "MILLIMETER":
            idx = mesh.index(int(sieve_size1))
            Result.set(milimeter[idx])

        elif Value1_selected == "MICRON" and Value2_selected == "MESH":
            idx = micron.index(int(sieve_size1))
            Result.set(mesh[idx])

        elif Value1_selected == "MICRON" and Value2_selected == "MILLIMETER":
            fin = sieve_size1/1000
            Result.set(f"{fin:g}")

        elif Value1_selected == "MILLIMETER" and Value2_selected == "MESH":
            idx = milimeter.index(float(sieve_size1))
            Result.set(mesh[idx])

        elif Value1_selected == "MILLIMETER" and Value2_selected == "MICRON":
            
            Result.set(int(sieve_size1*1000))
        else:
            Result.set("VALUE ERROR!")
    except ValueError:
        Result.set("VALUE ERROR!")
    except Exception as e:
        Result.set(f"ERROR: {e}")

#initializing the main window of the application using the customtkinter library. The window is set to a fixed size, given a title, and configured to not be resizable. Various labels, entry fields, and dropdown menus are created for user input, along with a button to trigger the conversion process. The layout is managed using a grid system, and event bindings are set up to validate user input and enable or disable the convert button accordingly.
win = ctk.CTk()
win.geometry("370x270")
win.title("Sieve size converter")
win.resizable(False, False)

#creating the labels, entry fields, and dropdown menus for user input. 
sieve_size=ctk.CTkEntry(master=win, width=220,height=35,text_color="black",font=("Helvetica",14),fg_color="#F8CB00",corner_radius=10)
sieve_size.grid(row=2,column=2,pady=10, padx=10)

ctk.CTkLabel(win,font=("Helvetica",14),text="FROM:",text_color="#04F1F1").grid(row=3,column=1,pady=10,padx=10)
from_unit1=ctk.StringVar(value="UNITS:")
from_unit=ctk.CTkOptionMenu(win,variable=from_unit1,width=170,corner_radius=10,values=["MICRON", "MESH", "MILLIMETER"],command=dropdownindicator)
from_unit.grid(row=3,column=2,pady=10, padx=10)

ctk.CTkLabel(win,font=("Helvetica",14),text="TO:",text_color="#04F1F1").grid(row=4,column=1,pady=10,padx=10)
to_unit1=ctk.StringVar(value="UNITS:")
to_unit=ctk.CTkOptionMenu(win,variable=to_unit1,width=170,corner_radius=10,values=["MICRON", "MESH", "MILLIMETER"],command=dropdownindicator)
to_unit.grid(row=4,column=2,pady=10, padx=10)


#output label to display the conversion result. The Result variable is a StringVar that holds the output value, which is updated by the sifterunit function based on user input and selections. The label is styled with specific font, text color, background color, and corner radius to match the application's design.
Result=ctk.StringVar()
ctk.CTkLabel(win,font=("Helvetica",14),text="RESULT:",text_color="#04F1F1").grid(row=5,column=1,pady=10,padx=10)
ctk.CTkLabel(win,textvariable=Result,font=("Helvetica",14),text_color="black",width=220,height=35,text="RESULT:",fg_color="#F8CB00",corner_radius=10).grid(row=5,column=2,pady=10,padx=10)

#button to execute the conversion process.
button=ctk.CTkButton(win,text="CONVERT",command=sifterunit,font=("Helvetica",14),width=140,text_color="black",corner_radius=10,fg_color="#04F1F1",hover_color="#6B04F1")
button.grid(row=6,column=2,pady=15,padx=0)
button.configure(state="disabled")


sieve_size.bind("<KeyRelease>", dd_entries_validation)


win.mainloop()
