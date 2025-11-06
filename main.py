# Modules Used:
# customtkinter: Used for designing the UI of the program
# CTkTable is used for designing tables
# filedialog is used to recieving acsv file from the user
# mysql.connector is used for connecting the MySQL database to the UI
# csv is used for reading the data from the csv file
import customtkinter
from CTkTable import *
from tkinter import filedialog
import mysql.connector as mysql
import csv


# Initializing the Connection between the database and the program
conn = mysql.connect(host="localhost", user = "college", password = "1234")
cursor = conn.cursor()
cursor.execute("Use hospital")


# Initializing the variable required
patient_list = []
medicine_list = []
running = 1


# creating the main window for the program
customtkinter.set_default_color_theme("dark-blue")
app = customtkinter.CTk()
app.title("my app")
app.geometry("500x500")

class patient:
    # Initialization of patient class
    def __init__(self,name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    #Function to open the patient addition window
    def add_patient():
        tex = [] #Records of new patients will be stored here temporarily

        # For adding a single record
        def add():
            global tex
            name = nameinp.get()
            age = ageinp.get()
            gender = genderinp.get()
            cursor.execute("Select max(id) from patient")
            patient_count = cursor.fetchone()[0]
            if patient_count == None:
                patient_count = 1
            dialog = customtkinter.CTkInputDialog(text=f"Patient added {name}, {age}, {gender}\nConfirm? (y/n)")
            if dialog.get_input().lower() == 'y':
                tex.append([name, age, gender])
                table = CTkTable(Paddwindow, row=len(tex), column=3, values=tex)
                table.grid(row=1, column=1, padx=20, pady=20)
            else:
                pass
            return tex

        # For adding multiple records via csv file
        def multi_add():
            global tex
            file_path = filedialog.askopenfilename(
                title="Select a CSV File",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
            )
            if file_path:
                tex = load_csv_data(file_path)
                table = CTkTable(Paddwindow, row=len(tex), column=3, values=tex)
                table.grid(row=1, column=1, padx=20, pady=20)

        #For loading the data from the csv file present in the given file path
        def load_csv_data(file_path):
            added_patients = []
            try:
                with open(file_path, newline='', encoding='utf-8') as csvfile:
                    reader = csv.reader(csvfile)
                    for row in reader:
                        print(row)
                        added_patients.append(patient(row[0], row[1],row[2]))
                    for pat in added_patients:
                        tex.append([pat.name, pat.age, pat.gender])
                    return tex
            except Exception as e:
                error_dialog = customtkinter.CTkInputDialog(text=f"Error loading CSV: {e}")

        #Final confirmation and storing the records into the database
        def confirm():
            global tex
            for i in tex[1::]:
                cursor.execute("Select max(id) from patient")
                patient_count = cursor.fetchone()[0]
                if patient_count == None:
                    patient_count = 0
                cursor.execute(f"insert into patient values({patient_count + 1},'{i[0]}',{i[1]},'{i[2]}')")
                conn.commit()
            print("records added")
        def cancel():
            Paddwindow.destroy()

        # UI design for the patient addition window
        Paddwindow = customtkinter.CTkToplevel(app)
        Paddwindow.geometry("800x600")
        Paddwindow.title("add patient")
        Paddwindow.grid_columnconfigure((0,1), weight=1)
        Paddwindow.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6,7), weight=5)
        title = customtkinter.CTkLabel(Paddwindow, text="add patient",font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        multiaddbutton = customtkinter.CTkButton(Paddwindow, text="add multiple patients via csv", command= multi_add)
        multiaddbutton.grid(row=1, column=0, padx=10, pady=10)
        nameinp = customtkinter.CTkEntry(Paddwindow,placeholder_text="Name")
        nameinp.grid(row = 2,column=0, padx=5, pady=5)
        ageinp = customtkinter.CTkEntry(Paddwindow, placeholder_text="Age")
        ageinp.grid(row=3, column=0, padx=5, pady=5)
        genderinp = customtkinter.CTkEntry(Paddwindow, placeholder_text="Gender (M/F)")
        genderinp.grid(row=4, column=0, padx=5, pady=5)
        addbutton = customtkinter.CTkButton(Paddwindow, text = "Add individual patient", command = add)
        addbutton.grid(row=5, column=0, padx=5, pady=5)
        table = CTkTable(Paddwindow, row=len(tex), column=3, values=tex)
        table.grid(row=1, column=1, padx=20, pady=20)
        confirmbutton = customtkinter.CTkButton(Paddwindow, text="confirm", command = confirm)
        confirmbutton.grid(row=6, column=0, padx=5, pady=5)
        cancelbutton = customtkinter.CTkButton(Paddwindow, text="cancel", command = cancel)
        cancelbutton.grid(row=7, column=0, padx=5, pady=5)

    # Function to open the patient searching window
    def search_patient():

        #Function to search for patient records matching with the given inputs
        def search():
            matches = []
            tex = ""
            name = nameinp.get()
            age = ageinp.get()
            gender = genderinp.get()
            cursor.execute("Select * from patient")
            patient_list = cursor.fetchall()
            for i in patient_list:
                if i[1] == name or i[2] == age or i[3] == gender:
                    matches.append(i)
                else:
                    pass
            if len(matches) == 0:
                tex = "No matches found"
            else:
                tex += f"Number of matches: {len(matches)}\n"
            for i in matches:
                tex += f"Name: {i[1]}\tAge: {i[2]}\tGender: {i[3]}\n"
            dialog = customtkinter.CTkInputDialog(text=tex)
            searchwindow.destroy()

        # UI design for the patient searching window
        searchwindow = customtkinter.CTkToplevel(app)
        searchwindow.geometry("400x500")
        searchwindow.title("search patient")
        searchwindow.grid_columnconfigure(0, weight=1)
        searchwindow.grid_rowconfigure((0, 1, 2, 3, 4), weight=5)
        title = customtkinter.CTkLabel(searchwindow, text="Search patient",font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        nameinp = customtkinter.CTkEntry(searchwindow, placeholder_text="Name")
        nameinp.grid(row=1, column=0, padx=5, pady=5)
        ageinp = customtkinter.CTkEntry(searchwindow, placeholder_text="Age")
        ageinp.grid(row=2, column=0, padx=5, pady=5)
        genderinp = customtkinter.CTkEntry(searchwindow, placeholder_text="Gender (M/F)")
        genderinp.grid(row=3, column=0, padx=5, pady=5)
        confirmbutton = customtkinter.CTkButton(searchwindow, text="confirm", command=search)
        confirmbutton.grid(row=4, column=0, padx=5, pady=5)

    # Function to open the patient deletion window
    def remove_patient():
        def remove():
            matches = []
            tex = ""
            name = nameinp.get()
            age = ageinp.get()
            gender = genderinp.get()
            cursor.execute("Select * from patient")
            patient_list = cursor.fetchall()
            for i in patient_list:
                if i[1] == name or i[2] == age or i[3] == gender:
                    matches.append(i)
                else:
                    pass
            if len(matches) == 0:
                tex = "No matches found"
            else:
                tex += f"Number of matches: {len(matches)}\n"
            for i in matches:
                tex += f"{matches.index(i)+1}. Name: {i[1]}\tAge: {i[2]}\tGender: {i[3]}\n"
            tex += "Select record"
            dialog = customtkinter.CTkInputDialog(text=tex)
            c = int(dialog.get_input()) - 1
            confirmationdialog = customtkinter.CTkInputDialog(text = f"Name: {matches[c][1]}\tAge: {matches[c][2]}\tGender: {matches[c][3]}\nConfirm? (y/n)")
            if confirmationdialog.get_input().lower() == 'y':
                removewindow.destroy()
                cursor.execute(f"select id from patient where name = '{matches[c][1]}' and age = {matches[c][2]} and gender = '{matches[c][3]}'")
                remid = cursor.fetchone()[0]
                cursor.execute(f"delete from patient where id = {remid}")
                conn.commit()
            else:
                pass

        # UI design for the patient deletion window
        removewindow = customtkinter.CTkToplevel(app)
        removewindow.geometry("400x500")
        removewindow.title("remove patient")
        removewindow.grid_columnconfigure(0, weight=1)
        removewindow.grid_rowconfigure((0, 1, 2, 3, 4), weight=5)
        title = customtkinter.CTkLabel(removewindow, text="Remove patient",font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        nameinp = customtkinter.CTkEntry(removewindow, placeholder_text="Name")
        nameinp.grid(row=1, column=0, padx=5, pady=5)
        ageinp = customtkinter.CTkEntry(removewindow, placeholder_text="Age")
        ageinp.grid(row=2, column=0, padx=5, pady=5)
        genderinp = customtkinter.CTkEntry(removewindow, placeholder_text="Gender (M/F)")
        genderinp.grid(row=3, column=0, padx=5, pady=5)
        confirmbutton = customtkinter.CTkButton(removewindow, text="confirm", command=remove)
        confirmbutton.grid(row=4, column=0, padx=5, pady=5)

class medicine:
    def __init__(self, name, stock, expiry, source):
        self.name = name
        self.stock = stock
        self.expiry = expiry
    def add_medicine():
        def add():
            name = nameinp.get()
            stock = stockinp.get()
            expiry = expiryinp.get()
            source = sourceinp.get()
            cursor.execute("Select max(id) from medicine")
            medicine_count = cursor.fetchone()[0]
            if medicine_count == None:
                medicine_count = 0
            dialog = customtkinter.CTkInputDialog(text=f"Medicine added {name}, {stock}, {expiry}, {source}\nConfirm? (y/n)")
            if dialog.get_input().lower() == 'y':
                Maddwindow.destroy()
                cursor.execute(f"insert into medicine values({medicine_count + 1},'{name}',{stock},'{expiry}','{source}')")
                conn.commit()
                print(name, stock, expiry,source)
            else:
                pass

        Maddwindow = customtkinter.CTkToplevel(app)
        Maddwindow.geometry("400x500")
        Maddwindow.title("add patient")
        Maddwindow.grid_columnconfigure((0, 1), weight=1)
        Maddwindow.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=5)
        title = customtkinter.CTkLabel(Maddwindow, text="add medicine", font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        nameinp = customtkinter.CTkEntry(Maddwindow, placeholder_text="Name")
        nameinp.grid(row=1, column=0, padx=5, pady=5)
        stockinp = customtkinter.CTkEntry(Maddwindow, placeholder_text="Stock")
        stockinp.grid(row=2, column=0, padx=5, pady=5)
        expiryinp = customtkinter.CTkEntry(Maddwindow, placeholder_text="Expiry Date (YYYY-MM-DD)")
        expiryinp.grid(row=3, column=0, padx=5, pady=5)
        sourceinp = customtkinter.CTkEntry(Maddwindow, placeholder_text="Source")
        sourceinp.grid(row=1, column=1, padx=5, pady=5)
        confirmbutton = customtkinter.CTkButton(Maddwindow, text="confirm", command=add)
        confirmbutton.grid(row=4, column=0, padx=5, pady=5)
    def check_stock():
        def check():
            header = ["Name","Stock Remaining","Expiry Date","Source"]
            tex = []
            tex.append(header)
            cursor.execute("Select * from medicine")
            matches = cursor.fetchall()
            sorted_matches = sorted(matches, key=lambda i: i[2])
            for i in sorted_matches:
                tex.append([i[1],i[2],i[3],i[4]])
            return tex
        tex = check()
        searchwindow = customtkinter.CTkToplevel(app)
        searchwindow.geometry("800x500")
        searchwindow.title("search patient")
        searchwindow.grid_columnconfigure(0, weight=1)
        searchwindow.grid_rowconfigure((0,1), weight=5)
        title = customtkinter.CTkLabel(searchwindow, text="Medicine Inventory", font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        table = CTkTable(searchwindow, row=len(tex), column=4, values=tex)
        table.grid(row=1, column=0, padx=20, pady=20)

    def remove_medicine():
        def remove():
            matches = []
            tex = ""
            name = nameinp.get()
            age = ageinp.get()
            gender = genderinp.get()
            cursor.execute("Select * from patient")
            patient_list = cursor.fetchall()
            for i in patient_list:
                if i[1] == name or i[2] == age or i[3] == gender:
                    matches.append(i)
                else:
                    pass
            if len(matches) == 0:
                tex = "No matches found"
            else:
                tex += f"Number of matches: {len(matches)}\n"
            for i in matches:
                tex += f"{matches.index(i)+1}. Name: {i[1]}\tAge: {i[2]}\tGender: {i[3]}\n"
            tex += "Select record"
            dialog = customtkinter.CTkInputDialog(text=tex)
            c = int(dialog.get_input()) - 1
            confirmationdialog = customtkinter.CTkInputDialog(text = f"Name: {matches[c][1]}\tAge: {matches[c][2]}\tGender: {matches[c][3]}\nConfirm? (y/n)")
            if confirmationdialog.get_input().lower() == 'y':
                removewindow.destroy()
                cursor.execute(f"select id from patient where name = '{matches[c][1]}' and age = {matches[c][2]} and gender = '{matches[c][3]}'")
                remid = cursor.fetchone()[0]
                cursor.execute(f"delete from patient where id = {remid}")
                conn.commit()
            else:
                pass
        removewindow = customtkinter.CTkToplevel(app)
        removewindow.geometry("400x500")
        removewindow.title("remove patient")
        removewindow.grid_columnconfigure(0, weight=1)
        removewindow.grid_rowconfigure((0, 1, 2, 3, 4), weight=5)
        title = customtkinter.CTkLabel(removewindow, text="Remove patient",font=("Arial Bold", 24))
        title.grid(row=0, column=0, padx=10, pady=10)
        nameinp = customtkinter.CTkEntry(removewindow, placeholder_text="Name")
        nameinp.grid(row=1, column=0, padx=5, pady=5)
        ageinp = customtkinter.CTkEntry(removewindow, placeholder_text="Age")
        ageinp.grid(row=2, column=0, padx=5, pady=5)
        genderinp = customtkinter.CTkEntry(removewindow, placeholder_text="Gender (M/F)")
        genderinp.grid(row=3, column=0, padx=5, pady=5)
        confirmbutton = customtkinter.CTkButton(removewindow, text="confirm", command=remove)
        confirmbutton.grid(row=4, column=0, padx=5, pady=5)


# UI design for the home window of the program
app.grid_columnconfigure((0,1), weight=1)
app.grid_rowconfigure((0,1), weight=1)

PFrame = customtkinter.CTkFrame(app)
PFrame.rowconfigure((0,1,2), weight=1)
PFrame.columnconfigure(0, weight=1)
PFrame.grid(row=2, column=0, padx=10, pady=5)

MFrame = customtkinter.CTkFrame(app)
MFrame.rowconfigure((0,1,2), weight=1)
MFrame.columnconfigure(0, weight=1)
MFrame.grid(row=2, column=1, padx=10, pady=10)

Title = customtkinter.CTkLabel(app, text="Hospital Management", font=("Arial Bold", 24))
Title.grid(row=0, column=0,columnspan = 2, padx=20, pady=20)

patient_title = customtkinter.CTkLabel(app, text="Patients", font=("Arial Bold", 18))
patient_title.grid(row=1, column=0, padx=20, pady=20)

PAddbutton = customtkinter.CTkButton(PFrame, text="Add New Patient", command = patient.add_patient)
PAddbutton.grid(row=0, column=0, padx=20, pady=20, sticky = "ew")

PSearchbutton = customtkinter.CTkButton(PFrame, text="Search Existing Patients", command = patient.search_patient)
PSearchbutton.grid(row=1, column=0, padx=20, pady=20, sticky = "ew")

PRemovebutton = customtkinter.CTkButton(PFrame, text="Remove Existing Patient", command = patient.remove_patient)
PRemovebutton.grid(row=2, column=0, padx=20, pady=20, sticky = "ew")

medicine_title = customtkinter.CTkLabel(app, text="Medicine", font=("Arial Bold", 18))
medicine_title.grid(row=1, column=1, padx=20, pady=20)

MAddbutton = customtkinter.CTkButton(MFrame, text="Add New Medicine", command = medicine.add_medicine)
MAddbutton.grid(row=0, column=1, padx=20, pady=20, sticky = "ew")

MCheckbutton =  customtkinter.CTkButton(MFrame, text="Check inventory", command = medicine.check_stock)
MCheckbutton.grid(row=1, column=1, padx=20, pady=20, sticky = "ew")

#Finalizing statements
app.mainloop()
cursor.close()
conn.close()