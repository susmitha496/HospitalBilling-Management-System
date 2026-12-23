import mysql.connector as db
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
import getpass
db_password =getpass.getpass("Enter MySQL password: ")

con = db.connect(
    user='root',
    password=db_password,
    host='localhost',
    database='hospital'
)

cur = con.cursor()

# Create Account
def create_account(username, password, role):

    username = username.strip()
    password = password.strip()

    if len(password) < 7:
        print("Password must contain at least 7 characters!")
        return

    try:
        cur.execute(
            """INSERT INTO users (username, password_hash, role)
               VALUES (%s, %s, %s)""",
            (username, password, role)
        )

        con.commit()
        print("Account created successfully!")

    except Exception as e:
        con.rollback()
        print("Error:", e)


# Login
def login():

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    cur.execute(
        "SELECT username, password_hash, role FROM users WHERE username = %s",
        (username,)
    )

    user = cur.fetchone()

    if user is not None and user[1] == password:
        print("Login successful!")
        print("Welcome", user[0])
        return user[2]

    else:
        print("Invalid username or password!")
        return None

def add_user():
    print("\n--- Create New User Account ---")
    username = input("Enter New Username: ")
    password = input("Enter New Password: ")

    create_account(username, password, "user")
#patient details
def add_patient():
    name=input("Enter patient name: ")
    age=int(input("Enter patient age: "))
    gender=input("Enter patient gender: ")
    phone=input("Enter patient phone number: ")
    address=input("Emter patient address: ")
    cur.execute(
        "SELECT patient_id FROM patients WHERE phone=%s",(phone,)
    )
    existing_patient=cur.fetchone()
    if existing_patient:
        print("patient already exist!")
        return
    query="""
    INSERT INTO patients(name,age, gender, phone, address)
    VALUES(%s,%s,%s,%s,%s)
    """
    values=(name, age, gender, phone, address)
            
    cur.execute(query,values)
    con.commit()
    print("Patient added successfully!")

    print("-" * 40)
    print("Patient Name:", name)
    print("Patient Age:", age)
    print("Patient Gender:", gender)
    print("Patient Phone:", phone)
    print("Patient Address:", address)
    print("-" * 40)


def view_patient():
    cur.execute("SELECT * FROM patients")
    data=cur.fetchall()
    print("\n---Patient Details---")
    for row in data:
        print(row)
#search patients
def search_patient():
    patient_id=int(input("Enter patient ID to search: "))
    cur.execute("SELECT * FROM patients WHERE patient_id=%s",(patient_id,))
    patient=cur.fetchone()
    if patient is None:
        print("patient is not found!")
    else:
        print("-"*70)
        print("patient details")
        labels=("Patient ID","patient name","age","gender","phone","address")
        for labels,value in zip(labels,patient):
            print(f"{labels}: {value}")
#update patient details
def update_patient():
    patient_id=int(input("Enter patient ID to update: "))
    cur.execute("SELECT * FROM patients WHERE patient_id=%s",(patient_id,))
    patient=cur.fetchone()
    if patient is None:
        print("patient is not found")
        return
    patient_name=input("Enter patient name: ")
    patient_age=int(input("Enter patient age: "))
    patient_gender=input("Enter patient gender: ")
    patient_phone=input("Enter patient phone: ")
    patient_address=input("Enter patient address" )
    cur.execute("""
                UPDATE patients SET name=%s,age=%s,gender=%s,phone=%s,address=%s
                WHERE patient_id=%s""",
                (patient_name,patient_age,patient_gender,patient_phone,patient_address,patient_id))
    con.commit()
    print("patient details updated successfully")
                    
#doctor details
def add_doctor():
    name=input("Enter doctor name: ")
    specilization=input("Enter specilization name: ")
    phone=input("Enter phone number: ")
    query="""
        SELECT doctor_id FROM doctors WHERE LOWER(name)=LOWER(%s) OR phone=%s
        """
    values=(name,phone)
    cur.execute(query,values)
    existing_doctor=cur.fetchone()
    cur.fetchall()
    if existing_doctor:
        print("Doctor already exists!")
        return
    counsultency_fee=float(input("Enter counsultency fee: "))
    query="""
    INSERT INTO doctors(name,specialization,phone,consultation_fee)
    VALUES(%s,%s,%s,%s)
    """
    values=(name,specilization,phone,counsultency_fee)
    cur.execute(query,values)
    con.commit()
    print("doctor added successfully")
def view_doctor():
    cur.execute("SELECT * FROM doctors")
    data=cur.fetchall()
    print("\n---Doctor Details---")
    for row in data:
        print(row)

#update doctor
def update_doctor():
    doctor_id=int(input("Enter doctor ID to update: "))
    cur.execute(
        "SELECT * FROM doctors WHERE doctor_id=%s",
        (doctor_id,)
    )
    doctor=cur.fetchone()
    if doctor is None:
        print("Doctor not found!")
        return
    print("Doctor found:",doctor[1])
    doctor_name=input("Enter doctor name: ")
    specilization=input("Enter new specilization: ")
    phone=input("Enter new phone number: ")
    counsultency_fee=float(input("Enter new consultency fee: "))
    cur.execute("""
        UPDATE doctors SET name=%s,specialization=%s,phone=%s,consultation_fee=%s WHERE doctor_id=%s
        """,(doctor_name,specilization,phone,counsultency_fee,doctor_id))
    con.commit()
    print("Doctor details updated successfully!")
                          
def add_treatment():
    name=input("Enter treatment name: ")
    cost=float(input("Enter treatment cost: "))
    cur.execute("INSERT INTO treatment(treatment_name,cost) VALUES(%s,%s)",(name,cost)
                )
    con.commit()
    print("treatment added successfully!")
def view_treatment():
    cur.execute("SELECT * FROM treatment")
    for row in cur.fetchall():
        print(row)

#add medicine
def add_medicine():
    name=input("Enter medicine name: ")
    price=float(input("Enter medicine price: "))
    stock=int(input("Enter stock quantity: "))
    if price<=0 or stock<0:
        print("Invalid price or stock!")
        return
    cur.execute(
        """INSERT INTO medicine(medicine_name,price,stock_quantity)
            VALUES (%s,%s,%s)""",(name,price,stock)
    )
    con.commit()
    print("Medicine added successfully")
#view medicine
def view_medicine():
    cur.execute("SELECT * FROM medicine")
    medicines=cur.fetchall()
    if not medicines:
        print("No medicines found!")
        return
    for row in medicines:
        print(row)
#update medicine
def update_medicine():
    medicine_id=int(input("Enter medicine ID: "))
    cur.execute(
        """SELECT medicine_name,price,stock_quantity FROM medicine WHERE medicine_id=%s""",
        (medicine_id,)
    )
    medicine=cur.fetchone()
    if medicine is None:
        print("Medicine is not found!")
        return
    print("Medicine Name:",medicine[0])
    print("Price:",medicine[1])
    print("Current Stock:",medicine[2])
    new_stock=int(input("Enter new stock quantity: "))
    if new_stock<0:
        print("Stock cannot ne negative!")
        return
    cur.execute(
        "UPDATE medicine SET stock_quantity=%s WHERE medicine_id=%s",
        (new_stock,medicine_id)
    )
    con.commit()
    print("Medicine stock updated successfully")
    print("Updated Stock:",new_stock)
#record medicine
def record_medicine():
    try:
        medicine_id = int(input("Enter medicine ID: "))
        patient_id=int(input("Enter patient ID: "))
        cur.execute(
            "SELECT name FROM patients WHERE patient_id=%s",
            (patient_id,)
        )
        patient = cur.fetchone()
        if patient is None:
            print("Patient not found!")
            return
        print("Patient Name:", patient[0])
        cur.execute(
            "SELECT medicine_name, price, stock_quantity "
            "FROM medicine WHERE medicine_id=%s",
            (medicine_id,)
        )
        medicine = cur.fetchone()
        if medicine is None:
            print("Medicine is not found!")
            return
        print("Medicine Name:", medicine[0])
        print("Price: Rs.", medicine[1])
        print("Available Stock:", medicine[2])
        quantity_sold = int(input("Enter quantity sold: "))
        if quantity_sold <= 0:
            print("Quantity must be greater than zero!")
            return
        if quantity_sold > medicine[2]:
            print("Insufficient stock!")
            return
        unit_price = float(medicine[1])
        total_amount = unit_price * quantity_sold
        remaining_stock = medicine[2] - quantity_sold
        cur.execute("""
            INSERT INTO medicine_sales(medicine_id,patient_id,quantity_sold,unit_price,total_amount,sale_date)
            VALUES (%s,%s,%s,%s,%s,NOW())
        """, (medicine_id,patient_id,quantity_sold,unit_price,total_amount))
        cur.execute("""
            UPDATE medicine
            SET stock_quantity = stock_quantity - %s
            WHERE medicine_id = %s
        """, (quantity_sold, medicine_id))
        con.commit()
        print("Medicine sale recorded successfully!")
        print("Medicine Name:", medicine[0])
        print("Quantity sold:", quantity_sold)
        print(f"Total Amount: Rs. {total_amount:.2f}")
        print("Remaining stock:", remaining_stock)
    except Exception as e:
        con.rollback()
        print("Sale failed:", e)
#view medicine sales
def view_medicine_sales():
    cur.execute("""
         SELECT s.sale_id,m.medicine_name,s.quantity_sold,s.unit_price,s.total_amount,
            s.sale_date FROM medicine_sales s
            JOIN medicine m ON s.medicine_id = m.medicine_id ORDER BY s.sale_id DESC
    """)
    sales = cur.fetchall()
    if not sales:
        print("No medicine sales found!")
        return
    print("-"*70)
    print("Medicine Sales History")
    for sale in sales:
        print("-"*70)
        print("Sale ID:", sale[0])
        print("Medicine Name:", sale[1])
        print("Quantity Sold:", sale[2])
        print("Unit Price: Rs.", sale[3])
        print("Total Amount: Rs.", sale[4])
        print("Sale Date:", sale[5])

#add consultation
def add_consultation():
    patient_id=int(input("Enter patient ID: "))
    doctor_id=int(input("Enter doctor ID: "))
    diagnosis=input("Enter Diagnosis: ")
    consultation_details=input("Enter Consultation details: ")
    treatment_id=int(input("Enter treatment ID: "))
    consultation_date=input("Enter consultation date(YYYY-MM-DD): ")
    cur.execute(
        "SELECT patient_id FROM patients WHERE patient_id=%s",(patient_id,)
    )
    if cur.fetchone() is None:
        print("Patient not found!")
        return
    cur.execute(
        "SELECT doctor_id FROM doctors WHERE doctor_id=%s",(doctor_id,)
    )
    if cur.fetchone() is None:
        print("Doctor not found!")
        return
    cur.execute(
        "SELECT treatment_id FROM treatment WHERE treatment_id=%s",(treatment_id,)
    )
    if cur.fetchone() is None:
        print("treatment not found!")
        return
    cur.execute(
        """INSERT INTO consultation(patient_id,doctor_id,diagnosis,consultation_details,treatment_id,consultation_date)
        VALUES (%s,%s,%s,%s,%s,%s)""",
        (patient_id,doctor_id,diagnosis,consultation_details,treatment_id,consultation_date))
    con.commit()
    print("Consultation added successfully!")
#view consultation
def view_consultation():
    cur.execute("""SELECT c.consultation_id,p.name,d.name,c.diagnosis,
                c.consultation_details,t.treatment_name,c.consultation_date
                FROM consultation c
                JOIN patients p ON c.patient_id=p.patient_id
                JOIN doctors d ON c.doctor_id=d.doctor_id
                JOIN treatment t ON c.treatment_id=t.treatment_id""")
    records=cur.fetchall()
    for row in records:
        print("Consultation ID:",row[0])
        print("Patient Name:",row[1])
        print("Doctor Name:",row[2])
        print("Diagnosis:",row[3])
        print("Consultation Details:",row[4])
        print("Treatment Name:",row[5])
        print("Consultation Date:",row[6])
        print('-'*50)
#bill generation
def generate_bill():
    patient_id=int(input("Enter patient ID: "))
    doctor_id=int(input("Enter doctor ID: "))
    treatment_id=int(input("Enter treatment ID: "))
    consultation_id=int(input("Enter consultation ID: "))
    cur.execute(
        "SELECT name FROM patients WHERE patient_id=%s",
                (patient_id,)
    )
    patient=cur.fetchone()
    if patient is None:
        print("Patient not found!")
        return
    cur.execute(
        "SELECT name,consultation_fee FROM doctors WHERE doctor_id=%s",
        (doctor_id,)
    )
    doctor=cur.fetchone()
    if doctor is None:
        print("Doctor not found!")
        return
    cur.execute(
        "SELECT treatment_name,cost FROM treatment WHERE treatment_id=%s",
        (treatment_id,)
    )
    treatment=cur.fetchone()
    if treatment is None:
        print("Treatment not found!")
        return
    cur.execute("""
        SELECT consultation_id FROM consultation
        WHERE consultation_id=%s AND patient_id=%s AND doctor_id=%s AND treatment_id=%s""",
                (consultation_id,patient_id,doctor_id,treatment_id))
    consultation=cur.fetchone()
    if consultation is None:
        print("Consultation not found or details do not match!")
        return
    consultation_fee=float(doctor[1])
    treatment_cost=float(treatment[1])
    cur.execute("""
        SELECT COALESCE(SUM(total_amount),0)
        FROM medicine_sales WHERE patient_id=%s AND bill_id IS NULL""",
                (patient_id,))
    medicine_charges=float(cur.fetchone()[0])
    print("Medicine Charges: Rs.",medicine_charges)
    other_charges=float(input("Enter other service charges: "))
    discount_percent=float(input("Enter discount percentage: "))
    tax_percent=float(input("Enter tax percentage: "))
    if other_charges<0 or medicine_charges<0:
        print("Charges cannot be negative!")
        return
    if not 0<= discount_percent<=100:
        print("Discount must be between 0 and 100!")
        return
    if not 0<= tax_percent<=100:
        print("Tax must be between 0 and 100!")
        return
    subtotal=(consultation_fee+treatment_cost+medicine_charges+other_charges)
    discount_amount=subtotal*discount_percent/100
    taxable_amount=subtotal-discount_amount
    tax_amount=taxable_amount*tax_percent/100
    total_amount=taxable_amount+tax_amount
    cur.execute("""
    INSERT INTO bills(
        patient_id, doctor_id, treatment_id, bill_date,
        consultation_fee, treatment_cost, medicine_charges,
        other_charges, subtotal, discount_percent,
        discount_amount, tax_percent, tax_amount,
        total_amount, grand_total, balance,
        payment_status, consultation_id
    )
    VALUES(
        %s,%s,%s,NOW(),%s,%s,%s,%s,%s,%s,%s,%s,%s,
        %s,%s,%s,%s,%s
    )""", (
    patient_id, doctor_id, treatment_id,
    consultation_fee, treatment_cost, medicine_charges,
    other_charges, subtotal, discount_percent,
    discount_amount, tax_percent, tax_amount,
    total_amount, total_amount, total_amount,
    "pending", consultation_id ))
    bill_id=cur.lastrowid
    cur.execute("""
        UPDATE medicine_sales SET bill_id=%s WHERE patient_id=%s AND bill_id IS NULL""",
               (bill_id,patient_id))
    con.commit()
    print("Generated Bill ID:", bill_id)
    print("="*40)
    print(' '*20, "Hospital Invoice", ' '*30)
    print('='*70)
    print("Patient Name      :",patient[0])
    print("Doctor Name       :",doctor[0])
    print("Treatment Name    :",treatment[0])
    print("Consultation ID:",consultation_id)
    print('-'*70)
    print(f"Consultation fee  : Rs.{consultation_fee:.2f}")
    print(f"Treatment cost   : Rs.{treatment_cost:.2f}")
    print(f"Medicine Charges : Rs.{medicine_charges:.2f}")
    print(f"Other Charges    : Rs.{other_charges:.2f}")
    print("-"*40)
    print(f"Subtotal         : Rs.{subtotal:.2f}")
    print(f"Discount({discount_percent:.2f}%) : -Rs.{discount_amount:.2f}")
    print(f"Tax({tax_percent:.2f}%) : Rs.{tax_amount:.2f}")
    print(f"Grand total  :Rs.{total_amount:.2f}")
    print("Payment Status: pending")
    print("="*40)     
    print("Invoice generated Successfully")

#add appointment
def add_appointment():
    patient_id=int(input("Enter patient ID: "))
    doctor_id=int(input("Enter doctor ID: "))
    appointment_date=input("Enter appointment date(YYYY-MM-DD): ")
    appointment_time=input("Enter appointment time(HH:MM:SS): ")
    cur.execute(
        "SELECT patient_id FROM patients WHERE patient_id = %s",
                (patient_id,)
    )
    patient=cur.fetchone()
    if patient is None:
        print("Patient not found!")
        return
    cur.execute(
        "SELECT consultation_fee FROM doctors WHERE doctor_id=%s",
        (doctor_id,))
    doctor=cur.fetchone()
    if doctor is None:
        print("Doctor not found!")
        return
    consultation_fee=doctor[0]
    cur.execute("""
        INSERT INTO appointments
        (patient_id, doctor_id, appointment_date, appointment_time,
        consultency_fee, appointment_status)
        VALUES(%s,%s,%s,%s,%s,%s)
        """,((patient_id, doctor_id, appointment_date,appointment_time, consultency_fee, "Booked")))
    con.commit()
    print("Appointment booked successfully!")
    print("Appointment Date:",appointment_date)
    print("Appointment Time:",appointment_time)
    print("Status: Booked")
    print("Consultency fee:",consultency_fee)
#view appointment
def view_appointment():
    cur.execute("""SELECT a.appointment_id,p.name,
                        d.name,a.appointment_date,
                        a.appointment_time,a.appointment_status,a.consultency_fee
                    FROM appointments a
                    JOIN patients p ON a.patient_id=p.patient_id
                    JOIN doctors d ON a.doctor_id=d.doctor_id
                    ORDER BY a.appointment_date,a.appointment_time
                    """)
    appointment=cur.fetchall()
    if not appointment:
        print("No appointments found!")
        return
    print('-'*70)
    print(' '*20, "Appointment Details", ' '*30)
    print('-'*70)
    for a in appointment:
        print('-'*70)
        for label,value in zip(
            ("Appoinment ID","Patient Name","Doctor Name","Appointment Date","Appointment Time","Appointment Status","Counsultancy fee"),a):
            print(f"{label:<20}:{value}")
        print('-'*70)
#update appointment
def update_appointment_status():
    appointment_id=int(input("Enter appointment ID: "))
    cur.execute(
        "SELECT appointment_status FROM appointments WHERE appointment_id=%s",
        (appointment_id,)
    )
    appointment=cur.fetchone()
    if appointment is None:
        print("Application is not found!")
        return
    print("1. Booked")
    print("2. Completed")
    print("3. Cancelled")
    choice=input("Enter new status: ")
    if choice=="1":
        status="Booked"
    elif choice=="2":
        status="Completed"
    elif choice=="3":
        status="Cancelled"
    else:
        print("Invalid choice")
        return
    db_status = "Scheduled" if status == "Booked" else status
    cur.execute(
        "UPDATE appointments SET appointment_status=%s, status=%s WHERE appointment_id=%s",
        (status,db_status,appointment_id)
    )
    con.commit()
    print("Appointment status updated successfully!")
    print("New status:",status)
    
#manage queue
def manage_queue():
    cur.execute("""
        SELECT
        a.appointment_id,p.name,d.name,a.appointment_date
        FROM appointments a
        JOIN patients p ON a.patient_id=p.patient_id
        JOIN doctors d ON a.doctor_id=d.doctor_id
        WHERE a.appointment_status = 'Booked'
        ORDER BY a.appointment_date,a.appointment_id
        """)
    queue=cur.fetchall()
    if not queue:
        print("No patients in the queue!")
        return
    print('='*70)
    print(' '*20, "Patient Queue", ' '*30)
    position=1
    for a in queue:
        print("-"*60)
        print("Queue position:",position)
        print("Appointment ID:",a[0])
        print("Patient Name:",a[1])
        print("Doctor Name:",a[2])
        print("Appointment date:",a[3])
        if position==1:
            print("Status: Next in queue")
        else:
            print("Status: Waiting")
        position+=1
          
#view all bills
def view_bill():
    cur.execute("""
    SELECT
        b.bill_id,p.name,d.name,t.treatment_name,b.consultation_fee,b.treatment_cost,
        b.medicine_charges,b.other_charges,b.subtotal,b.discount_percent,
        b.discount_amount,b.tax_percent,b.tax_amount,b.total_amount,b.payment_status
    FROM bills b
    JOIN patients p ON b.patient_id=p.patient_id
    JOIN doctors d ON b.doctor_id=d.doctor_id
    JOIN treatment t ON b.treatment_id=t.treatment_id ORDER BY b.bill_id DESC
    """)
    bills=cur.fetchall()
    if not bills:
        print("No bills found!")
        return
    for bill in bills:
        print('='*70)
        print("Bill ID:",bill[0])
        print("patient Name:",bill[1])
        print("Doctor Name:",bill[2])
        print("Treatment Name:",bill[3])
        print(f"consultation fee: Rs.{float(bill[4]):.2f}")
        print(f"Treatment cost: Rs.{float(bill[5]):.2f}")
        print(f"Medicine Charges: Rs.{float(bill[6]):.2f}")
        print(f"Other Charges: Rs.{float(bill[7]):.2f}")
        print(f"Subtotal: Rs.{float(bill[8]):.2f}")
        print(f"Discount ({float(bill[9]):.2f}%): -Rs. {float(bill[10]):.2f}")
        print(f"Tax ({float(bill[11]):.2f}%): Rs. {float(bill[12]):.2f}")
        print(f"Grand Total: Rs. {bill[13]:.2f}")
        print("Payment status:",bill[14])
        print("-"*70)
#update payment
def update_payment():
    bill_id = int(input("Enter bill ID: "))

    cur.execute("""
        SELECT total_amount, paid_amount, balance
        FROM bills
        WHERE bill_id=%s
    """, (bill_id,))

    bill = cur.fetchone()

    if bill is None:
        print("Bill not found!")
        return

    total_amount = float(bill[0])
    paid_amount = float(bill[1] or 0)
    balance = float(bill[2])

    if balance <= 0:
        print("This bill is already fully paid!")
        return

    print("Total Bill Amount: Rs.", total_amount)
    print("Already Paid: Rs.", paid_amount)
    print("Remaining Balance: Rs.", balance)

    amount = float(input("Enter payment amount: "))

    if amount <= 0:
        print("Payment amount must be greater than zero!")
        return

    if amount > balance:
        print("Payment cannot exceed the remaining balance!")
        return

    print("\n1. Cash")
    print("2. UPI")
    print("3. Card")

    choice = input("Select payment method: ")

    if choice == "1":
        method = "Cash"
    elif choice == "2":
        method = "UPI"
    elif choice == "3":
        method = "Card"
    else:
        print("Invalid payment method!")
        return

    transaction_id = input("Enter transaction ID (or press Enter): ").strip()
    if transaction_id == "":
        transaction_id = None

    new_paid_amount = paid_amount + amount
    new_balance = total_amount - new_paid_amount

    if new_balance <= 0.01:
        new_balance = 0
        payment_status = "Paid"
        status = "Paid"
    else:
        payment_status = "Partially Paid" if new_paid_amount > 0 else "Unpaid"
        status = payment_status

    try:
        # Store payment transaction
        cur.execute("""
            INSERT INTO payments
            (bill_id, amount, method, transaction_id)
            VALUES (%s, %s, %s, %s)
        """, (bill_id, amount, method, transaction_id))

        # Update bill details
        cur.execute("""
            UPDATE bills
            SET paid_amount=%s,
                balance=%s,
                payment_status=%s,
                payment_method=%s,
                status=%s
            WHERE bill_id=%s
        """, (
            new_paid_amount,
            new_balance,
            payment_status,
            method,
            status,
            bill_id
        ))

        con.commit()

        print("\nPayment recorded successfully!")
        print("Payment Amount: Rs.", amount)
        print("Payment Method:", method)
        print("Total Paid: Rs.", new_paid_amount)
        print("Remaining Balance: Rs.", new_balance)
        print("Payment Status:", payment_status)

    except Exception as e:
        con.rollback()
        print("Payment failed:", e)
#bill search
def search_bill():
    bill_id=int(input("Enter bill ID to search: "))
    query="""
    SELECT
        b.bill_id,p.name,d.name,t.treatment_name,b.total_amount,b.payment_status
    FROM bills b
    JOIN patients p ON b.patient_id=p.patient_id
    JOIN doctors d ON b.doctor_id=d.doctor_id
    JOIN treatment t ON b.treatment_id=t.treatment_id
    WHERE b.bill_id=%s
    """
    cur.execute(query,(bill_id,))
    bill=cur.fetchone()
    if bill:
        print("-"*70)
        print("Bill Details")
        print("-"*70)
        print("Bill ID:",bill[0])
        print("Patient name:",bill[1])
        print("Doctor name:",bill[2])
        print("Treatment name:",bill[3])
        print("Total amount:",bill[4])
        print("Payment status:",bill[5])
    else:
        print("Bill ID is not found!")
#generate invoice
def generate_pdf_invoice():
    bill_id=int(input("Enter bill ID: "))
    cur.execute("""
        SELECT
        b.bill_id,p.name,d.name,t.treatment_name,b.consultation_fee,b.treatment_cost,
        b.medicine_charges,b.other_charges,b.subtotal,b.discount_percent,
        b.discount_amount,b.tax_percent,b.tax_amount,b.total_amount,b.payment_status,b.bill_date,b.payment_method
    FROM bills b
    JOIN patients p ON b.patient_id=p.patient_id
    JOIN doctors d ON b.doctor_id=d.doctor_id
    JOIN treatment t ON b.treatment_id=t.treatment_id WHERE b.bill_id=%s
    """,(bill_id,))
    bill=cur.fetchone()
    if bill is None:
        print("Bill is not found!")
        return
    cur.execute("""
    SELECT
        m.medicine_name,
        SUM(ms.quantity_sold),
        ms.unit_price,
        SUM(ms.total_amount)
    FROM medicine_sales ms
    JOIN medicine m
        ON ms.medicine_id = m.medicine_id
    WHERE ms.bill_id = %s
    GROUP BY m.medicine_id, m.medicine_name, ms.unit_price
    """, (bill_id,))
    medicines = cur.fetchall()
    filename=f"Invoice_{bill_id}_new.pdf"
    pdf=SimpleDocTemplate(filename,pagesize=A4,rightMargin=40,leftMargin=40,topMargin=40,bottomMargin=40)
    styles=getSampleStyleSheet()
    content=[]
    title=Paragraph(
        "HOSPITAL BILL/INVOICE",
        styles["Title"]
    )
    content.append(title)
    content.append(Spacer(1,15))
    invoice_data=[
        ["Invoice No:", f"INV-{bill[0]:04d}",
         "Date:", str(bill[15])],
        ["Patient Name:", str(bill[1]),
         "Doctor Name:", str(bill[2])]
    ]
    invoice_table = Table(
        invoice_data,
        colWidths=[85, 145, 85, 145]
    )
    invoice_table.setStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ])
    content.append(invoice_table)
    content.append(Spacer(1,15))
    content.append(
        Paragraph(
            f"<b>Treatment:</b> {bill[3]}",
            styles["Normal"]
        )
    )
    content.append(Spacer(1,15))
    data=[
        ["Description", "Qty", "Rate (Rs.)", "Amount (Rs.)"]
    ]
    data.append([
        "Consultation Fee","1",f"{float(bill[4]):.2f}",f"{float(bill[4]):.2f}"
    ])
    data.append([
        "Treatment Cost","1",f"{float(bill[5]):.2f}",f"{float(bill[5]):.2f}"
    ])
    if medicines:
        for medicine in medicines:
            data.append([
                str(medicine[0]),  # Tablet Name
                str(medicine[1]),  # Quantity
                f"{float(medicine[2]):.2f}",
                f"{float(medicine[3]):.2f}"
        ])
        medicine_total = sum(
            float(medicine[3]) for medicine in medicines
        )
        difference = float(bill[6]) - medicine_total
        if abs(difference) > 0.01:
            data.append([
                "Other Medicine Charges","1",
                f"{difference:.2f}",f"{difference:.2f}"
            ])
    elif float(bill[6]) > 0:
        data.append([
            "Medicine Charges","1",
            f"{float(bill[6]):.2f}",f"{float(bill[6]):.2f}"
        ]) 
    data.append([
        "Other Charges",
        "1",
        f"{float(bill[7]):.2f}",
        f"{float(bill[7]):.2f}"
    ])
    data.append([
        "Subtotal", "", "",f"{float(bill[8]):.2f}"
    ])
    data.append([
        f"Discount ({float(bill[9]):.2f}%)","", "",f"-{float(bill[10]):.2f}"
    ])
    data.append([
        f"Tax ({float(bill[11]):.2f}%)","", "",f"{float(bill[12]):.2f}"
    ])
    data.append([
        "GRAND TOTAL", "", "",f"{float(bill[13]):.2f}"
    ])
    data.append([
        "Payment Status", "", "",str(bill[14])
    ])
    data.append([
        "Payment Method", "", "",str(bill[16] or "Not specified")
    ])
    bill_table = Table(
        data,colWidths=[210, 55, 90, 105],repeatRows=1
    )
    bill_table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.teal),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("BACKGROUND", (0, -4), (-1, -4), colors.lightgrey),
        ("FONTNAME", (0, -4), (-1, -4), "Helvetica-Bold"),
        ("BACKGROUND", (0, -3), (-1, -3), colors.whitesmoke),
        ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("BACKGROUND", (0, -5), (-1, -5), colors.lightyellow),
        ("FONTNAME", (0, -5), (-1, -5), "Helvetica-Bold")
    ])
    content.append(bill_table)
    content.append(Spacer(1, 25))

    # Footer
    footer = Paragraph(
        "Thank you for visiting our hospital!",
        styles["Normal"]
    )
    content.append(footer)
    pdf.build(content)
    print("PDF invoice generated successfully!")
    print("File name:", filename)

def daily_collection_report():
    print("-"*70)
    print("Daily Collection Report")
    print("-"*70)
    report_date = input(
        "Enter date (YYYY-MM-DD), or press Enter for today: "
    ).strip()
    if report_date == "":
        cur.execute("""
            SELECT bill_date,COUNT(*) AS total_bills,
                COALESCE(SUM(total_amount), 0) AS total_collection
            FROM bills WHERE Date(bill_date) = CURDATE()
              AND LOWER(payment_status) = 'paid'
            GROUP BY bill_date
        """)
    else:
        cur.execute("""
            SELECT bill_date,COUNT(*) AS total_bills,
                COALESCE(SUM(total_amount), 0) AS total_collection
            FROM bills WHERE Date(bill_date)= %s
              AND LOWER(payment_status) = 'paid'
            GROUP BY bill_date
        """, (report_date,))
    result = cur.fetchone()
    if result:
        print("\nDate:", result[0])
        print("Paid Bills:", result[1])
        print("Total Collection: Rs.", result[2])
    else:
        print("No paid bills found for this date.")


def patient_visit_report():
    print("\n" + "=" * 70)
    print("Patient Visit Report")
    print("=" * 70)
    cur.execute("""
        SELECT p.patient_id,p.name,COUNT(c.consultation_id) AS total_visits,
            MAX(c.consultation_date) AS last_visit
        FROM patients p
        LEFT JOIN consultation c
            ON p.patient_id = c.patient_id
        GROUP BY p.patient_id, p.name
        ORDER BY p.patient_id
    """)
    records = cur.fetchall()
    if records:
        print("{:<12} {:<22} {:<15} {:<15}".format(
            "Patient ID", "Patient Name", "Total Visits", "Last Visit"
        ))
        print("-" * 70)
        for row in records:
            print("{:<12} {:<22} {:<15} {:<15}".format(
                row[0],row[1],row[2],
                str(row[3]) if row[3] else "No visits"
            ))
    else:
        print("No patient records found.")


def doctor_wise_report():
    print("\n" + "=" * 75)
    print("Doctor-wise Report")
    print("=" * 75)
    cur.execute("""
        SELECT
            d.doctor_id,d.name,d.specialization,
            COUNT(DISTINCT c.consultation_id) AS total_consultations,
            COUNT(DISTINCT b.bill_id) AS total_bills
        FROM doctors d
        LEFT JOIN consultation c
            ON d.doctor_id = c.doctor_id
        LEFT JOIN bills b
            ON d.doctor_id = b.doctor_id
        GROUP BY
            d.doctor_id,d.name,d.specialization ORDER BY d.doctor_id
    """)
    records = cur.fetchall()
    if records:
        print("{:<10} {:<20} {:<18} {:<15} {:<10}".format(
            "Doctor ID","Doctor Name","Specialization","Consultations","Bills"
        ))
        print("-" * 75)
        for row in records:
            print("{:<10} {:<20} {:<18} {:<15} {:<10}".format(
                row[0],row[1],row[2] or "N/A",row[3],row[4]
            ))
    else:
        print("No doctor records found.")


def payment_report():
    print("\n" + "=" * 80)
    print("Payment Report")
    print("=" * 80)
    cur.execute("""
        SELECT
            b.bill_id,p.name,b.bill_date,b.total_amount,b.payment_status,b.payment_method
        FROM bills b
        JOIN patients p ON b.patient_id = p.patient_id ORDER BY b.bill_id
    """)
    records = cur.fetchall()
    if records:
        print("{:<8} {:<18} {:<13} {:<14} {:<12} {:<12}".format(
            "Bill ID", "Patient", "Bill Date","Amount", "Status", "Method"
        ))
        print("-" * 80)
        for row in records:
            print("{:<8} {:<18} {:<13} {:<14} {:<12} {:<12}".format(
                row[0],row[1],str(row[2]) if row[2] else "N/A",
                "Rs. " + str(row[3]) if row[3] is not None else "Rs. 0.00",
                row[4] or "Pending",row[5] or "N/A"
            ))
    else:
        print("No payment records found.")


def medicine_sales_report():
    print("\n" + "=" * 90)
    print("Medicine Sales Report")
    print("=" * 90)
    cur.execute("""
        SELECT
            ms.sale_id,m.medicine_name,ms.quantity_sold,ms.unit_price,ms.total_amount,ms.sale_date
        FROM medicine_sales ms
        JOIN medicine m ON ms.medicine_id = m.medicine_id ORDER BY ms.sale_id
    """)

    records = cur.fetchall()
    if records:
        print("{:<8} {:<20} {:<10} {:<12} {:<14} {:<12}".format(
            "Sale ID", "Medicine", "Quantity","Unit Price", "Total Amount", "Sale Date"
        ))
        print("-" * 90)
        total_sales = 0
        for row in records:
            print("{:<8} {:<20} {:<10} {:<12} {:<14} {:<12}".format(
                row[0],row[1],row[2],
                "Rs. " + str(row[3]),
                "Rs. " + str(row[4]),
                str(row[5]) if row[5] else "N/A"
            ))
            total_sales += row[4]
        print("-" * 90)
        print("Total Medicine Sales: Rs.", total_sales)
    else:
        print("No medicine sales records found.")


def due_amount_report():
    print("\n" + "=" * 80)
    print("Due Amount Report")
    print("=" * 80)
    cur.execute("""SELECT b.bill_id, p.name, b.total_amount,b.payment_status, b.balance FROM bills b
                JOIN patients p ON b.patient_id = p.patient_id
                WHERE b.balance > 0
                ORDER BY b.bill_id """)   
    records = cur.fetchall()
    if records:
        print("{:<10} {:<20} {:<18} {:<15} {:<15}".format(
            "Bill ID", "Patient", "Bill Amount","Status", "Due Amount"
        ))
        print("-" * 80)
        total_due = 0
        for row in records:
            amount = row[2] if row[2] is not None else 0
            total_due += amount
            print("{:<10} {:<20} {:<18} {:<15} {:<15}".format(
                row[0],row[1],"Rs. " + str(amount),row[3],"Rs. " + str(amount)
            ))
        print("-" * 80)
        print("Total Due Amount: Rs.", total_due)
    else:
        print("No pending payments. No due amount!")

def admin_menu():
    while True:
        print('='*70)
        print(' '*20, "Hospital Billing System-Admin menu", ' '*30)
        print('='*70)
        print("1. Add Patient")
        print("2. View Patient")
        print("3. Search patient")
        print("4. Update patient")
        print("5. Add Doctor")
        print("6. View Doctor")
        print("7. Update Doctor")
        print("8. Add Treatment")
        print("9. View Treatment")
        print("10. Add medicine")
        print("11. View medicine")
        print("12. Update medicine")
        print("13. Record medicine")
        print("14. view medicine sales")
        print("15. Add Consultation")
        print("16. View Consultation")
        print("17. Generate Bill")
        print("18. Add appointment")
        print("19. View appointment")
        print("20. Manage queue")
        print("21. View Bill")
        print("22. Update payment status")
        print("23. Search bill by ID")
        print("24. Update appointment")
        print("25. Generate PDF invoice")
        
        print("\n--- Reports and Analytics ---")
        print("26. Daily Collection Report")
        print("27. Patient Visit Report")
        print("28. Doctor-wise Report")
        print("29. Payment Report")
        print("30. Medicine Sales Report")
        print("31. Due Amount Report")
        print("32. Add New User")
        print("33. Exit")
        choice=input("Enter your choice: ")
        try:
            if choice=="1":
                add_patient()
            elif choice=="2":
                view_patient()
            elif choice=="3":
                search_patient()
            elif choice=="4":
                update_patient()
            elif choice=="5":
                add_doctor()
            elif choice=="6":
                view_doctor()
            elif choice=="7":
                update_doctor()
            elif choice=="8":
                add_treatment()
            elif choice=="9":
                view_treatment()
            elif choice=="10":
                add_medicine()
            elif choice=="11":
                view_medicine()
            elif choice=="12":
                update_medicine()
            elif choice=="13":
                record_medicine()
            elif choice=="14":
                view_medicine_sales()
            elif choice=="15":
                add_consultation()
            elif choice=="16":
                view_consultation()
            elif choice=="17":
                confirm=input("Generate a new bill?(YES/NO): ").strip().lower()
                if confirm=="yes":
                    print("Yes condition working")
                    generate_bill()
                elif confirm=="no":
                    print("Bill generation cancelled.")
                else:
                    print("Please enter yes or no.")
            elif choice=="18":
                add_appointment()
            elif choice=="19":
                view_appointment()
            elif choice=="20":
                manage_queue()
            elif choice=="21":
                view_bill()
            elif choice=="22":
                update_payment()
            elif choice=="23":
                search_bill()
            elif choice=="24":
                update_appointment_status()
            elif choice=="25":
                generate_pdf_invoice()
            elif choice == "26":
                daily_collection_report()
            elif choice == "27":
                patient_visit_report()
            elif choice == "28":
                doctor_wise_report()
            elif choice == "29":
                payment_report()
            elif choice == "30":
                medicine_sales_report()
            elif choice == "31":
                due_amount_report()
            elif choice == "32":
                add_user()
            elif choice== "33":
                print("Thank you for using Hospital Billing System!")
                break
            else:
                print("Invalid choice! Try again.")
        except Exception as e:
            con.rollback()
            print("Error:",e)
def user_menu():
    while True:
        print("=" * 60)
        print("Hospital Billing System - User Menu")
        print("=" * 60)

        print("1. Add Patient")
        print("2. View Patient")
        print("3. Search Patient")
        print("4. View Doctor")
        print("5. View Treatment")
        print("6. View Medicine")
        print("7. Add Consultation")
        print("8. View Consultation")
        print("9. Add Appointment")
        print("10. View Appointment")
        print("11. Manage Queue")
        print("12. View Bill")
        print("13. Search Bill")
        print("14. Generate PDF Invoice")
        print("15. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                add_patient()
            elif choice == "2":
                view_patient()
            elif choice == "3":
                search_patient()
            elif choice == "4":
                view_doctor()
            elif choice == "5":
                view_treatment()
            elif choice == "6":
                view_medicine()
            elif choice == "7":
                add_consultation()
            elif choice == "8":
                view_consultation()
            elif choice == "9":
                add_appointment()
            elif choice == "10":
                view_appointment()
            elif choice == "11":
                manage_queue()
            elif choice == "12":
                view_bill()
            elif choice == "13":
                search_bill()
            elif choice == "14":
                generate_pdf_invoice()
            elif choice == "15":
                print("Thank you!")
                break
            else:
                print("Invalid choice!")

        except Exception as e:
            con.rollback()
            print("Error:", e)
            
while True:
    print("\n" + "=" * 40)
    print("     HOSPITAL BILLING SYSTEM")
    print("=" * 40)
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")

    choice = input("Choose your role: ")

    if choice == "1":
        role = login()

        if role == "admin":
            print("Welcome Admin!")
            admin_menu()
        else:
            print("Admin login failed or access denied!")

    elif choice == "2":
        role = login()

        if role == "user":
            print("Welcome User!")
            user_menu()
        else:
            print("User login failed or access denied!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

cur.close()
con.close()
