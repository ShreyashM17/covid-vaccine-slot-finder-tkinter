# importing all functions required for the program
import math
import random
import smtplib
from datetime import date
from tkinter import *
from tkinter import Frame
import webbrowser
import requests
import sqlite3
import verify
from time import sleep


# Creating window to get user's age
def age():
    global frame_age_screen
    global age_screen
    age_screen = Toplevel(screen)
    age_screen.iconbitmap("images.ico")
    Canvas(age_screen, height=600, width=900).pack()
    bg_age_screen = PhotoImage(file="sign up.png")
    Label(age_screen, image=bg_age_screen).place(relheight=1, relwidth=1)
    frame_age_screen = Frame(age_screen, bg="sky blue")
    frame_age_screen.place(relx=0.5, rely=0.25, relheight=0.5, relwidth=0.5, anchor="n")
    global Age
    global Age_in
    Age = StringVar()
    Label(frame_age_screen, text="Enter your age", bg="Sky blue", font=("Bold", 40)).place(relx=0.5, rely=0.1,
                                                                                           anchor="n")
    Age_in = Entry(frame_age_screen, textvariable=Age)
    Age_in.place(relx=0.5, rely=0.4, anchor="n", relheight=0.15, relwidth=0.15)
    Button(frame_age_screen, text="ENTER", command=valid_age, font="Bold").place(relx=0.5, rely=0.7, relheight=0.15,
                                                                                 relwidth=0.35, anchor="n")
    age_screen.mainloop()


# Validating whether user is 18+
def valid_age():
    global age
    age = Age.get()
    try:
        if int(age) >= 18:
            sign_up()
        else:
            Label(frame_age_screen, text="Age is less than 18 or Invalid", bg="Sky Blue", fg="Red", font="Bold").place(
                relx=0.5,
                rely=0.9,
                anchor="n")
            Age_in.delete(0, END)
    except:
        Label(frame_age_screen, text="Age is less than 18 or Invalid", bg="Sky Blue", fg="Red", font="Bold").place(
            relx=0.5,
            rely=0.9,
            anchor="n")
        Age_in.delete(0, END)


# Creating Window for taking email id for sign up
def sign_up():
    global register_screen
    register_screen = Toplevel(age_screen)
    register_screen.iconbitmap("images.ico")
    register_screen.title("Registration")
    Canvas(register_screen, height=600, width=900).pack()
    background_image1 = PhotoImage(file="sign up.png")
    background_lable1 = Label(register_screen, image=background_image1)
    background_lable1.place(relheight=1, relwidth=1)
    global frame_register_screen
    frame_register_screen = Frame(register_screen, bg="sky blue")
    frame_register_screen.place(relx=0.5, rely=0.25, relheight=0.5, relwidth=0.5, anchor="n")
    global email
    global email_entry
    email = StringVar()
    Label(frame_register_screen, text="Please enter valid detail", font=("Bold", 25), bg="sky blue").place(relx=0.5,
                                                                                                           rely=0.1,
                                                                                                           anchor="n")
    email_lable = Label(frame_register_screen, text="Email id * ", font=40, bg="sky blue", fg="red")
    email_lable.place(relx=0.5, rely=0.25, anchor="n")
    email_entry = Entry(frame_register_screen, textvariable=email, font=40)
    email_entry.place(relx=0.35, rely=0.35, anchor="n", relheight=0.15, relwidth=0.45)
    Button(frame_register_screen, text="Generate OTP", bg="blue", command=emaill, font='bold').place(relx=0.75,
                                                                                                     rely=0.35,
                                                                                                     relheight=0.15,
                                                                                                     relwidth=0.40,
                                                                                                     anchor="n")
    register_screen.mainloop()


# Checking whether the entered email id is in correct format
def emaill():
    data_base = sqlite3.connect("User_data.db")
    cursor = data_base.cursor()
    cursor.execute("SELECT * FROM User_information WHERE email_id=(?)", (email.get(),))
    if len(cursor.fetchall()) != 0:
        Label(frame_register_screen, text="Mail id already registered", bg="sky blue", fg="red", font="bold").place(
            relx=0.5,
            rely=0.8, relwidth=0.5)
    else:
        global emailin
        emailin = email.get()
        b = verify.email(emailin)
        if b:
            otp()
        else:
            Label(frame_register_screen, text="Invalid Mail id", bg="sky blue", fg="red", font="bold").place(relx=0.5,
                                                                                                             rely=0.8,
                                                                                                             relwidth=0.5)
            email_entry.delete(0, END)


# Generating OTP to verify email id
def otp():
    global OTP
    global a
    a = StringVar()
    global email_in
    email_in = email.get()
    digits = "0123456789"
    OTP = ""
    for i in range(6):
        OTP += digits[math.floor(random.random() * 10)]
    otp = OTP + " is your OTP"
    msg = otp
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login("portalverifymail@gmail.com", "yhbnhhscalevpyvs")
    s.sendmail('&&&&&&&&&&&', email_in, msg)
    Label(frame_register_screen, text="Enter OTP received on your mail", bg="sky blue", fg="Red").place(relx=0.5,
                                                                                                        rely=0.55,
                                                                                                        anchor="n")
    global otp_entry
    otp_entry = Entry(frame_register_screen, textvariable=a, font=40)
    otp_entry.place(relx=0.35, rely=0.65, anchor="n", relheight=0.15, relwidth=0.45)
    Button(frame_register_screen, text="Verify", font="Bold", bg="blue", command=emailverify).place(relx=0.75,
                                                                                                    rely=0.65,
                                                                                                    anchor="n",
                                                                                                    relheight=0.15,
                                                                                                    relwidth=0.45)


# Verify the otp entered by user and otp generated by us are they both equal or not
def emailverify():
    otp1 = str(a.get())
    if otp1 == OTP:
        Label(frame_register_screen, text="Email has been Verified", bg="sky blue", fg="green", font="bold").place(
            relx=0.5, rely=0.85, anchor="n", relwidth=0.5)
        password2()
    else:
        Label(frame_register_screen, text="Incorrect OTP", bg="sky blue", fg="green", font="bold").place(relx=0.5,
                                                                                                         rely=0.85,
                                                                                                         anchor="n",
                                                                                                         relwidth=0.5)
        otp_entry.delete(0, END)


# take password from user
def password2():
    global password_screen
    password_screen = Toplevel(register_screen)
    password_screen.iconbitmap("images.ico")
    Canvas(password_screen, height=600, width=900).pack()
    background_image = PhotoImage(file="sign up.png")
    background_lable = Label(password_screen, image=background_image)
    background_lable.place(relheight=1, relwidth=1)
    password_screen.title("New Password")
    global frame_password_screen
    frame_password_screen = Frame(password_screen, bg="sky blue")
    frame_password_screen.place(relx=0.5, rely=0.25, relheight=0.5, relwidth=0.5, anchor="n")
    global password
    global password1
    password = StringVar()
    password1 = StringVar()
    global password_entry
    global password1_entry
    Label(frame_password_screen,
          text="Password must be 6 to 12 characters long\n Must contain digits,letters and symbols",
          bg="sky blue", font='Bold').place(relx=0.5, rely=0.1, anchor="n")
    password_lable = Label(frame_password_screen, text="New Password*", fg='red', bg="sky blue", font='Bold')
    password_lable.place(relx=0.5, rely=0.3, anchor="n")
    password_entry = Entry(frame_password_screen, textvariable=password, show="*", font=35)
    password_entry.place(relx=0.5, rely=0.4, anchor="n", relheight=0.1, relwidth=0.5)

    password1_lable = Label(frame_password_screen, text="Re-enter Password*", fg='red', bg="sky blue", font='Bold')
    password1_lable.place(relx=0.5, rely=0.5, anchor="n")
    password1_entry = Entry(frame_password_screen, textvariable=password1, show="*", font=35)
    password1_entry.place(relx=0.5, rely=0.6, anchor="n", relheight=0.1, relwidth=0.5)
    Button(frame_password_screen, text="Submit", width=10, height=1, bg="blue", command=match).place(relx=0.5,
                                                                                                     rely=0.75,
                                                                                                     anchor="n",
                                                                                                     relheight=0.1,
                                                                                                     relwidth=0.5)
    password_screen.mainloop()


# check wheter the password entered in confirm password equal to new password
def match():
    global password_in
    password_in = password.get()
    password1_in = password1.get()
    if password_in == password1_in:
        b = verify.password(password_in)
        if b:
            Label(frame_password_screen, text="Password Saved", bg="sky blue", fg="green", font="Bold").place(relx=0.5,
                                                                                                              rely=0.9,
                                                                                                              anchor="n",
                                                                                                              relwidth=0.5)
            document()
        else:
            Label(frame_password_screen, text="Weak password", bg="sky blue", fg="Red", font="bold").place(relx=0.5,
                                                                                                           rely=0.9,
                                                                                                           anchor="n",
                                                                                                           relwidth=0.5)
            password_entry.delete(0, END)
            password1_entry.delete(0, END)
    else:
        Label(frame_password_screen, text="Passwords doesn't match", bg="sky blue", fg="Red", font="bold").place(
            relx=0.5, rely=0.9, anchor="n", relwidth=0.5)
        password_entry.delete(0, END)
        password1_entry.delete(0, END)


# Taking user details such as name, phone number, document details
def document():
    global pan_in, aadhar_in
    pan_in, aadhar_in = "", ""
    global ID_type
    global document_screen
    document_screen = Toplevel(register_screen)
    document_screen.iconbitmap("images.ico")
    document_screen.title("Document Verification")
    Canvas(document_screen, height=600, width=900).pack()
    background_image2 = PhotoImage(file="sign up.png")
    background_lable2 = Label(document_screen, image=background_image2)
    background_lable2.place(relheight=1, relwidth=1)
    global frame_document_screen
    global First_name
    global Last_name
    global Mobile_number
    global ID
    frame_document_screen = Frame(document_screen, bg="Sky blue")
    frame_document_screen.place(relx=0.5, rely=0.1, relheight=0.75, relwidth=0.5, anchor="n")
    First_name = StringVar()
    Last_name = StringVar()
    Mobile_number = StringVar()
    ID = StringVar()
    Label(frame_document_screen, text="Fill in the details correctly", font="Bold", bg="sky blue").place(relx=0.5,
                                                                                                         rely=0.025,
                                                                                                         anchor="n")
    Label(frame_document_screen, text="Enter your First Name", bg='sky blue', fg="red").place(relx=0.5, rely=0.1,
                                                                                              anchor="n")
    First_name_in = Entry(frame_document_screen, textvariable=First_name, font=30)
    First_name_in.place(relx=0.5, rely=0.15, anchor="n", relheight=0.07, relwidth=0.5)
    Label(frame_document_screen, text="Enter your Last name", bg="sky blue", fg="red").place(relx=0.5, rely=0.25,
                                                                                             anchor="n")
    Last_name_in = Entry(frame_document_screen, textvariable=Last_name, font=30)
    Last_name_in.place(relx=0.5, rely=0.30, anchor="n", relheight=0.07, relwidth=0.5)
    Label(frame_document_screen, text="Enter Your Mobile Number", bg="sky blue", fg="red").place(relx=0.5, rely=0.4,
                                                                                                 anchor="n")
    Mobile_number_in = Entry(frame_document_screen, textvariable=Mobile_number, font=30)
    Mobile_number_in.place(relx=0.5, rely=0.45, anchor="n", relheight=0.07, relwidth=0.5)
    Label(frame_document_screen, text="Select one of the following document", bg="sky blue", fg="red").place(relx=0.5,
                                                                                                             rely=0.55,
                                                                                                             anchor="n")
    opt = IntVar()
    aadhar_ = Radiobutton(frame_document_screen, text="Aadhar Card", var=opt, value=1, command=aadhar_card,
                          bg="sky blue")
    aadhar_.place(relx=0.5, rely=0.60, anchor="n")
    pan_ = Radiobutton(frame_document_screen, text="PAN CARD", var=opt, value=2, command=pan_card, bg="sky blue")
    pan_.place(relx=0.5, rely=0.65, anchor="n")
    document_screen.mainloop()


# Taking Aadhaar number as input
def aadhar_card():
    global aadhar
    global aadhar_input
    aadhar = StringVar()
    Label(frame_document_screen, text="Enter your Aadhar Number", bg="sky blue", fg="red").place(relx=0.5, rely=0.70,
                                                                                                 anchor="n")
    aadhar_input = Entry(frame_document_screen, textvariable=aadhar, font=30)
    aadhar_input.place(relx=0.5, rely=0.75, anchor="n", relheight=0.07, relwidth=0.5)
    Button(frame_document_screen, text="Submit", command=aadhar_verify).place(relx=0.5, rely=0.85, relheight=0.07,
                                                                              relwidth=0.3, anchor="n")


# Verify the aadhar card number
def aadhar_verify():
    global ID_type
    global aadhar_in
    aadhar_in = aadhar.get()
    a = verify.aadhar(aadhar_in)
    if a:
        Label(frame_document_screen, text="Document have been verified", bg="sky blue", fg="green").place(relx=0.5,
                                                                                                          rely=0.95,
                                                                                                          anchor="n")
        ID_type = "aadhar"
        data()
    else:
        Label(frame_document_screen, text="Invalid Input", bg="sky blue", fg="red").place(relx=0.5, rely=0.95,
                                                                                          anchor="n")
        aadhar_input.delete(0, END)


# Taking pan_card number as input
def pan_card():
    global pancard
    global pan_input
    pancard = StringVar()
    Label(frame_document_screen, text="Enter your Permanent account Number", bg="sky blue", fg="red").place(relx=0.5,
                                                                                                            rely=0.70,
                                                                                                            anchor="n")
    pan_input = Entry(frame_document_screen, textvariable=pancard, font=30)
    pan_input.place(relx=0.5, rely=0.75, anchor="n", relheight=0.07, relwidth=0.5)
    Button(frame_document_screen, text="Submit", command=pan_verify).place(relx=0.5, rely=0.85, relheight=0.07,
                                                                           relwidth=0.3, anchor="n")


# Verifying pan_card details
def pan_verify():
    global ID_type
    global pan_in
    pan_in = pancard.get()
    c = verify.pan(pan_in)
    if c:
        Label(frame_document_screen, text="Document have been verified", bg="sky blue", fg="green").place(relx=0.5,
                                                                                                          rely=0.95,
                                                                                                          anchor="n")
        data()
        ID_type = "Pan card"
    else:
        Label(frame_document_screen, text="Invalid Input", bg="sky blue", fg="red").place(relx=0.5, rely=0.95,
                                                                                          anchor="n")
        pan_input.delete(0, END)


# storing the data of user in data_base= User_data.db
def data():
    age = Age.get()
    data = sqlite3.connect("User_data.db")
    name = First_name.get()
    name1 = Last_name.get()
    mobile_number = Mobile_number.get()
    ID_number = str(aadhar_in) + str(pan_in)
    cursor = data.cursor()
    cursor.execute("INSERT INTO User_information(email_id,password,first_name,last_name,\
                      phone_number,age,ID_proof,ID_number)\
                      VALUES(?,?,?,?,?,?,?,?)",
                   (email_in, password_in, name, name1, mobile_number, age, ID_type, ID_number))
    data.commit()
    data.close()
    login()


# Generating login screen
def login():
    global login_screen
    login_screen = Toplevel(screen)
    login_screen.iconbitmap("images.ico")
    login_screen.title("Login")
    Canvas(login_screen, height=600, width=900).pack()
    background = PhotoImage(file="sign up.png")
    backgroundl = Label(login_screen, image=background)
    backgroundl.place(relheight=1, relwidth=1)
    global frame_login_screen
    frame_login_screen = Frame(login_screen, bg="sky blue")
    frame_login_screen.place(relx=0.5, rely=0.25, relheight=0.5, relwidth=0.5, anchor="n")
    Label(frame_login_screen, text="Enter Login Details", font="Bold", bg="sky blue").place(relx=0.5, rely=0.1,
                                                                                            anchor="n")
    Label(frame_login_screen, text="Enter your registered mail id*", fg="red", bg="sky blue").place(relx=0.5, rely=0.25,
                                                                                                    anchor="n")
    global emaill
    emaill = StringVar()
    global emaill_input
    emaill_input = Entry(frame_login_screen, textvariable=emaill, font=30)
    emaill_input.place(relx=0.5, rely=0.35, relheight=0.1, relwidth=0.5, anchor="n")
    global passwordl
    global password_inl
    passwordl = StringVar()
    Label(frame_login_screen, text="Enter password*", fg="red", bg="sky blue").place(relx=0.5, rely=0.50, anchor="n")
    password_inl = Entry(frame_login_screen, textvariable=passwordl, show="*", font=30)
    password_inl.place(relx=0.5, rely=0.60, relheight=0.1, relwidth=0.5, anchor="n")
    Button(frame_login_screen, text="Login", command=check, font="Bold").place(relx=0.5, rely=0.75, relheight=0.15,
                                                                               relwidth=0.2, anchor="n")
    login_screen.mainloop()


# checking whether the email_id and password are correct or registered
def check():
    global emaill_in, password, full_name, age_in, contact, e
    emaill_in = emaill.get()
    passwordl_in = passwordl.get()
    counter = 0
    try:
        data = sqlite3.connect("User_data.db")
        cursor = data.cursor()
        cursor.execute("SELECT * FROM User_information WHERE email_id=(?)", (emaill_in,))
        current_data = cursor.fetchall()
        for all in current_data:
            password = all[1]
            full_name = all[2] + " " + all[3]
            contact = all[4]
            age_in = all[5]
        if counter == 1:
            e.destroy()
        if passwordl_in == password:
            e = Label(frame_login_screen, text="Login successful", bg="sky blue", fg="green")
            e.place(relx=0.5, rely=0.90, anchor="n", relwidth=0.3)
            main_screen()
        data.close()
    except:
        e = Label(frame_login_screen, text="Invalid id or password", bg="sky blue", fg="red")
        e.place(relx=0.5, rely=0.90, anchor="n", relwidth=0.3)
        emaill_input.delete(0, END)
        password_inl.delete(0, END)


# Main_screen which contains all the contents of app
def main_screen():
    global main_screen1
    name = ("Hello" + " " + full_name)
    main_screen1 = Toplevel(login_screen)
    main_screen1.iconbitmap("images.ico")
    main_screen1.title("Dashboard")
    Canvas(main_screen1, height=600, width=900).pack()
    background_main = PhotoImage(file="bg1.png")
    background_main_label = Label(main_screen1, image=background_main)
    background_main_label.place(relheight=1, relwidth=1)
    main_screen_frame = Frame(main_screen1, bg="#B4CFEC")
    main_screen_frame.place(relx=0.5, rely=0.15, relheight=0.7, relwidth=0.5, anchor="n")
    Label(main_screen_frame, text=name, font=("Bold", 20), bg="#B4CFEC").place(relx=0.5, rely=0.1, anchor="n")
    Button(main_screen_frame, text="Search for vaccination centre", command=search).place(relx=0.5, rely=0.25,
                                                                                          relheight=0.1, relwidth=0.5,
                                                                                          anchor="n")
    Button(main_screen_frame, text="Book a slot", command=slot).place(relx=0.5, rely=0.45, relheight=0.1, relwidth=0.5,
                                                                      anchor="n")
    Button(main_screen_frame, text="Verify Vaccination Certificate", command=certificate).place(relx=0.5, rely=0.65,
                                                                                                relheight=0.1,
                                                                                                relwidth=0.5,
                                                                                                anchor="n")
    Button(main_screen_frame, text="Log out", command=logout).place(relx=0.5, rely=0.85, relheight=0.1, relwidth=0.5,
                                                                    anchor="n")
    main_screen1.mainloop()


# To search available vaccination slot using pincode
def search():
    global search_screen
    global search_frame
    search_screen = Toplevel(main_screen1)
    search_screen.iconbitmap("images.ico")
    Canvas(search_screen, height=600, width=900).pack()
    search_img = PhotoImage(file="bg1.png")
    Label(search_screen, image=search_img).place(relheight=1, relwidth=1)
    search_frame = Frame(search_screen, bg="#B4CFEC")
    search_frame.place(relx=0.5, rely=0.1, relheight=0.8, relwidth=0.5, anchor="n")
    search_screen.title("Search for vaccination centre")
    Label(search_frame, text="Enter the pincode", bg="#B4CFEC", font=("bold", 25)).place(relx=0.5, rely=0.1, anchor="n")
    global pin_entry
    global pin
    pin = StringVar()
    pin_entry = Entry(search_frame, textvariable=pin, font=30)
    pin_entry.place(relx=0.125, rely=0.2, relheight=0.1, relwidth=0.5)
    Button(search_frame, text="Search", font="bold", command=centres_by_pin).place(relx=0.675, rely=0.2, relheight=0.1,
                                                                                   relwidth=0.2)
    search_screen.mainloop()


# Output of available slots in that area
def centres_by_pin():
    scrollbarx = Scrollbar(search_frame, orient='horizontal')
    scrollbarx.place(relx=0.125, rely=0.8, relwidth=0.75)
    scrollbary = Scrollbar(search_frame)
    scrollbary.place(relx=0.875, rely=0.3, relheight=0.5)
    data = Text(search_frame, wrap=NONE, xscrollcommand=scrollbarx.set, yscrollcommand=scrollbary.set, font=20)
    today = date.today()
    today = today.strftime("%d-%m-%Y")
    pin_in = pin.get()
    url = 'https://cdn-api.co-vin.in/api/v2/appointment/sessions/public/findByPin?pincode={a}&date={b}'.format(a=pin_in,
                                                                                                               b=today)
    header = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                            'Chrome/90.0.4430.93 Safari/537.36)'}
    result = requests.get(url, headers=header)
    result = result.json()
    i = 0
    for j in result['sessions']:
        if result['sessions'][i]['min_age_limit'] <= age_in:
            info = "Centre name: " + str(result['sessions'][i]['name']) + "\nMinimum age limit: " + \
                   str(result['sessions'][i]['min_age_limit']) + "\nAvailable Capacity:" + \
                   str(result['sessions'][i]['available_capacity']) + \
                   "\nFee type:" + str(result['sessions'][i]['fee_type']) + \
                   "\nAddress: " + str(result['sessions'][i]['address']) + "\n\n"
            data.insert(END, info)
        i = i + 1
    data.place(relx=0.5, rely=0.3, relheight=0.5, relwidth=0.75, anchor="n")
    scrollbarx.config(command=data.xview)
    scrollbary.config(command=data.yview)


# To book a slot
def slot():
    webbrowser.open_new_tab("https://selfregistration.cowin.gov.in/")


# to verify certificate
def certificate():
    webbrowser.open_new_tab("https://verify.cowin.gov.in/")


# to logout
def logout():
    main_screen1.destroy()
    e.destroy()
    emaill_input.delete(0, END)
    password_inl.delete(0, END)
    login()


# Initial screen of program
def start():
    global screen
    screen = Tk()
    screen.iconbitmap("images.ico")
    screen.title("Vaccination portal")
    Canvas(screen, height=600, width=900).pack()
    background_image = PhotoImage(file="sign up.png")
    background_lable = Label(screen, image=background_image)
    background_lable.place(relheight=1, relwidth=1)
    Button(screen, text="SIGN UP", font=('Arial', 35), command=age).place(relx=0.5, rely=0.25, relheight=0.15,
                                                                          relwidth=0.4,
                                                                          anchor="n")
    Button(screen, text="LOGIN", font=('Arial', 35), command=login).place(relx=0.5, rely=0.5, relheight=0.15,
                                                                          relwidth=0.4,
                                                                          anchor="n")
    screen.mainloop()


# Calling the start of the program
start()
