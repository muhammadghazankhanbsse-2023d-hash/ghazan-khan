from tkinter import *
from tkinter import ttk
import logic
import database
from auth import LoginWindow

class HospitalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System v2.0")
        self.root.geometry("1100x600")
        
        # UI Variables
        self.name_var = StringVar()
        self.age_var = StringVar()
        self.gender_var = StringVar()
        self.blood_var = StringVar()
        self.contact_var = StringVar()
        self.doctor_var = StringVar()  # For Doctor Selection
        self.search_var = StringVar()  # For Search Functionality

        # --- Header ---
        header_frame = Frame(self.root, bg="#2c3e50")
        header_frame.pack(side=TOP, fill=X)
        
        Label(header_frame, text="HOSPITAL MANAGEMENT SYSTEM", font=("Arial", 18, "bold"), 
              bg="#2c3e50", fg="white", pady=10).pack(side=LEFT, padx=20)
        
        # Added Logout Button
        Button(header_frame, text="Logout", command=self.logout, bg="#e74c3c", 
               fg="white", bd=0, padx=15, pady=5).pack(side=RIGHT, padx=20)
        
       

        # --- Left Side: Input Form ---
        form_frame = LabelFrame(self.root, text="Patient Registration", font=("Arial", 12, "bold"),
                                bd=2, relief=GROOVE, padx=10, pady=10)
        form_frame.place(x=20, y=70, width=340, height=480)

        # Form Fields
        fields = [("Patient Name:", self.name_var), ("Age:", self.age_var), 
                  ("Blood Group:", self.blood_var), ("Contact:", self.contact_var)]
        
        for i, (txt, var) in enumerate(fields):
            Label(form_frame, text=txt).grid(row=i, column=0, sticky="w", pady=8)
            Entry(form_frame, textvariable=var, width=25).grid(row=i, column=1)

        Label(form_frame, text="Gender:").grid(row=4, column=0, sticky="w", pady=8)
        ttk.Combobox(form_frame, textvariable=self.gender_var, 
                     values=("Male", "Female", "Other"), state="readonly", width=23).grid(row=4, column=1)

        Label(form_frame, text="Assign Doctor:").grid(row=5, column=0, sticky="w", pady=8)
        self.doc_menu = ttk.Combobox(form_frame, textvariable=self.doctor_var, state="readonly", width=23)
        self.doc_menu.grid(row=5, column=1)
        self.load_doctors()

        # Action Buttons
        btn_container = Frame(form_frame)
        btn_container.grid(row=6, columnspan=2, pady=20)
        
        # Add this near your other action buttons (Add Patient, etc.)
        Button(btn_container, text="Manage Doctors", command=self.open_doctor_manager, bg="#8e44ad", fg="white", width=15).pack(pady=5)
        Button(btn_container, text="Add Patient", command=self.add_patient, bg="#27ae60", fg="white", width=15).pack(pady=5)
        Button(btn_container, text="Export CSV", command=logic.export_to_csv, bg="#3498db", fg="white", width=15).pack(pady=5)
        Button(btn_container, text="Clear", command=self.clear_fields, bg="#95a5a6", fg="white", width=15).pack(pady=5)
       
        # --- Right Side: Table View & Search ---
        data_frame = Frame(self.root, bd=2, relief=GROOVE)
        data_frame.place(x=380, y=70, width=690, height=480)

        # Search Bar
        search_frame = Frame(data_frame)
        search_frame.pack(side=TOP, fill=X, padx=10, pady=10)
        
        Label(search_frame, text="Search:").pack(side=LEFT)
        Entry(search_frame, textvariable=self.search_var, width=30).pack(side=LEFT, padx=10)
        Button(search_frame, text="Search", command=self.refresh_table, bg="#2c3e50", fg="white").pack(side=LEFT)
        Button(search_frame, text="Delete Selected", command=self.delete_patient, bg="#e74c3c", fg="white").pack(side=RIGHT)

        # Treeview Table
        scroll_y = Scrollbar(data_frame, orient=VERTICAL)
        self.table = ttk.Treeview(data_frame, columns=("id", "name", "age", "gender", "blood", "contact", "doctor"), 
                                  yscrollcommand=scroll_y.set, show="headings")
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.table.yview)

        # Set Headings
        cols = {"id":"ID", "name":"Name", "age":"Age", "gender":"Gender", "blood":"Blood", "contact":"Contact", "doctor":"Doctor"}
        for k, v in cols.items():
            self.table.heading(k, text=v)
            self.table.column(k, width=90)
        
        self.table.pack(fill=BOTH, expand=1)
        self.refresh_table()

    def load_doctors(self):
        """Populates the Doctor Dropdown from the database."""
        docs = database.get_doctors_list()
        self.doc_menu['values'] = [f"{d[0]}: {d[1]} ({d[2]})" for d in docs]

    def add_patient(self):
        """Passes data to logic layer including doctor info."""
        success = logic.save_patient_logic(
            self.name_var.get(), self.age_var.get(), self.gender_var.get(), 
            self.blood_var.get(), self.contact_var.get(), self.doctor_var.get()
        )
        if success:
            self.refresh_table()
            self.clear_fields()

    def delete_patient(self):
        selected_item = self.table.selection()
        if selected_item:
            patient_id = self.table.item(selected_item)['values'][0]
            if logic.remove_patient_logic(patient_id):
                self.refresh_table()

    def refresh_table(self):
        """Updates table with search filtering support."""
        self.table.delete(*self.table.get_children())
        search_query = self.search_var.get()
        for row in database.get_all_patients(search_query):
            self.table.insert('', END, values=row)

    def clear_fields(self):
        for var in [self.name_var, self.age_var, self.gender_var, self.blood_var, self.contact_var, self.doctor_var]:
            var.set("")

    def logout(self):
        """Closes current window and restarts the app logic."""
        self.root.destroy()
        start_app()

    def open_doctor_manager(self):
        """Opens a popup window to add or remove doctors."""
        self.doc_win = Toplevel(self.root)
        self.doc_win.title("Manage Doctors")
        self.doc_win.geometry("500x400")

        # Input Fields
        Label(self.doc_win, text="Doctor Name:").grid(row=0, column=0, padx=10, pady=10)
        doc_name_var = StringVar()
        Entry(self.doc_win, textvariable=doc_name_var).grid(row=0, column=1)

        Label(self.doc_win, text="Specialization:").grid(row=1, column=0, padx=10, pady=10)
        doc_spec_var = StringVar()
        Entry(self.doc_win, textvariable=doc_spec_var).grid(row=1, column=1)

        def add_doc():
            if logic.save_doctor_logic(doc_name_var.get(), doc_spec_var.get()):
                self.load_doctors() # Update main dropdown
                refresh_doc_list()
                doc_name_var.set("")
                doc_spec_var.set("")

        Button(self.doc_win, text="Add Doctor", command=add_doc, bg="green", fg="white").grid(row=2, columnspan=2, pady=10)

        # List of Doctors to Remove
        self.doc_listbox = Listbox(self.doc_win, width=50)
        self.doc_listbox.grid(row=3, columnspan=2, padx=10, pady=10)

        def refresh_doc_list():
            self.doc_listbox.delete(0, END)
            for d in database.get_doctors_list():
                self.doc_listbox.insert(END, f"{d[0]}: {d[1]} ({d[2]})")

        def delete_doc():
            selected = self.doc_listbox.get(ACTIVE)
            if selected:
                d_id = selected.split(":")[0]
                if logic.remove_doctor_logic(d_id):
                    refresh_doc_list()
                    self.load_doctors() # Update main dropdown

        Button(self.doc_win, text="Delete Selected Doctor", command=delete_doc, bg="red", fg="white").grid(row=4, columnspan=2)
        
        refresh_doc_list()

# --- THE STARTUP LOGIC ---
def start_app():
    root = Tk()
    database.init_db() # Setup tables if they don't exist

    def success():
        # Clear the Login widgets and load the main app
        for widget in root.winfo_children():
            widget.destroy()
        HospitalApp(root)

    # Launch Login screen
    LoginWindow(root, on_success=success)
    root.mainloop()

if __name__ == "__main__":
    start_app()