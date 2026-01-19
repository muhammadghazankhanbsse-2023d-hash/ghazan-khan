import database
import csv
from tkinter import messagebox

def save_patient_logic(name, age, gender, blood, contact, doc_info):
    """
    Validates patient data and saves it to the database.
    Expects doc_info in the format "ID: Name"
    """
    if not (name.strip() and age.strip() and contact.strip() and doc_info):
        messagebox.showerror("Error", "All fields are required!")
        return False
    
    try:
        # Extract ID from the combobox string "1: Dr. Smith (Cardiology)"
        doc_id = doc_info.split(":")[0]
        
        database.add_patient_to_db(name, age, gender, blood, contact, doc_id)
        messagebox.showinfo("Success", f"Patient {name} assigned to doctor successfully.")
        return True
    except Exception as e:
        messagebox.showerror("Error", f"Could not save patient: {e}")
        return False

def remove_patient_logic(p_id):
    """Deletes a patient record after confirmation."""
    if not p_id:
        messagebox.showwarning("Warning", "Please select a patient from the table first!")
        return False
    
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?")
    if confirm:
        try:
            database.delete_patient_from_db(p_id)
            messagebox.showinfo("Deleted", "Patient record removed.")
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Delete failed: {e}")
            return False
    return False

def export_to_csv():
    """Exports all patient and doctor data to a CSV file."""
    data = database.get_all_patients()
    if not data:
        messagebox.showwarning("No Data", "There are no records to export.")
        return
        
    try:
        with open("hospital_patient_records.csv", "w", newline="") as f:
            writer = csv.writer(f)
            # CSV Header
            writer.writerow(["ID", "Patient Name", "Age", "Gender", "Blood Group", "Contact", "Assigned Doctor"])
            writer.writerows(data)
        messagebox.showinfo("Export Success", "Records saved to hospital_patient_records.csv")
    except Exception as e:
        messagebox.showerror("Export Error", f"Failed to save file: {e}")

# --- New Feature: Doctor Management Logic ---
def add_doctor_logic(name, spec):
    """Logic to add a new doctor to the database."""
    if not (name.strip() and spec.strip()):
        messagebox.showerror("Error", "Doctor Name and Specialization are required!")
        return False
    try:
        # Note: You'll need to add add_doctor_to_db to your database.py if not present
        conn = database.sqlite3.connect("hospital.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO doctors (name, specialization) VALUES (?, ?)", (name, spec))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", f"Doctor {name} added to the system.")
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False
    

def save_doctor_logic(name, spec):
    if name.strip() == "" or spec.strip() == "":
        messagebox.showerror("Error", "All doctor fields are required!")
        return False
    database.add_doctor_to_db(name, spec)
    messagebox.showinfo("Success", f"Doctor {name} added successfully!")
    return True

def remove_doctor_logic(doc_id):
    if not doc_id:
        messagebox.showwarning("Warning", "Select a doctor to remove!")
        return False
    database.delete_doctor_from_db(doc_id)
    messagebox.showinfo("Success", "Doctor removed from system.")
    return True