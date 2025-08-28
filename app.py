from cryptography.fernet import Fernet
from tkinter import filedialog
from PIL import Image
import customtkinter as ctk
import google.generativeai as genai
import json, os, time, threading
import socket
import pyperclip

import db_helper


api_key = open('gemini_api.key').read()
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")
code_file_path = ""

theme = True
img1 = ctk.CTkImage(light_image=Image.open("assets/moon.png"), size=(35, 35))
img2 = ctk.CTkImage(light_image=Image.open("assets/sun.png"), size=(35, 35))
copy_img = ctk.CTkImage(light_image=Image.open("assets/copy.png"), size=(20, 20))
def change_theme():
    global theme
    if theme:
        ctk.set_appearance_mode('light')
        theme_changer_label.configure(image=img1)
        theme = False
    else:
        ctk.set_appearance_mode('dark')
        theme_changer_label.configure(image=img2)
        theme = True

def upload_code_file():
    global code_file_path
    file_path = filedialog.askopenfilename(
        filetypes=[("Code Files", "*.py *.java *.js *.cpp *.c *.php"), ("All Files", "*.*")]
    )
    if file_path:
        code_file_path = file_path
        uploaded_file_label.configure(text=file_path.split("/")[-1]) 
        uploaded_file_label.configure(text_color="white", font=('serif', 12, 'normal'))
        red_canvas.configure(fg_color='transparent')
        yellow_canvas.configure(fg_color='yellow')
        green_canvas.configure(fg_color='transparent')

def copy_text():
    code_display.configure(state='normal')

    if not code_display.get('1.0', 'end-1c').strip():
        display_error.configure(text="", text_color="red")
        display_error.configure(text="Nothing to copy")
        return

    text = code_display.get('1.0', 'end-1c')
    pyperclip.copy(text)
    display_error.configure(text="", text_color="cyan")
    display_error.configure(text="Data copied to clipboard")
    code_display.configure(state='disabled')

def get_language(file_extension):
    if file_extension == ".c" :
        return "C"
    elif file_extension == ".java":
        return "Java"
    elif file_extension == ".cpp":
        return "C++"
    elif file_extension == ".py":
        return "Python"
    elif file_extension == ".js":
        return "JavaScript"
    elif file_extension == ".php":
        return "PHP"
    
def reset_green_light():
    time.sleep(5)  # wait for 5 seconds
    green_canvas.configure(fg_color='transparent')

def save_mcd_file():
    global code_file_path
    
    entry_name_err.configure(text="")
    entry_roll_err.configure(text="")
    entry_exam_err.configure(text="")
    entry_problem_err.configure(text="")
    uploaded_file_label.configure(text=uploaded_file_label.cget("text"), text_color="white", font=('serif', 12, 'normal'))

    has_error = False

    if not code_file_path or code_file_path == "No file selected":
        uploaded_file_label.configure(text="*Upload a file", text_color="red", font=('serif', 10, 'bold'))
        has_error = True

    if not entry_name.get().strip():
        entry_name_err.configure(text="*Enter your name")
        has_error = True

    if not entry_roll.get().strip():
        entry_roll_err.configure(text="*Enter roll number")
        has_error = True

    if not entry_exam.get().strip():
        entry_exam_err.configure(text="*Enter exam name")
        has_error = True

    if not textbox_problem.get("1.0", "end-1c").strip():
        entry_problem_err.configure(text="*Enter problem statement")
        has_error = True    
        
    if has_error: 
        red_canvas.configure(fg_color='red')
        yellow_canvas.configure(fg_color='transparent')
        green_canvas.configure(fg_color='transparent')
        return    

    file_path = filedialog.asksaveasfilename(
        defaultextension=".mcd",
        filetypes=[("MetaCode Files", "*.mcd")]
    )
    if file_path:
        student_name = entry_name.get()
        roll_no = entry_roll.get()
        exam_name = entry_exam.get()
        problem_statement = textbox_problem.get("1.0", "end-1c")

        code_file = code_file_path
        file_extension = os.path.splitext(code_file_path)[1]
        language = get_language(file_extension)
        code_content = ""
        if code_file != "No file selected":
            try:
                with open(code_file, "r", encoding="utf-8") as f:
                    code_content = f.read()
            except Exception as e:
                code_content = f"[Error reading file: {e}]"
        
        key = Fernet.generate_key()
        cipher = Fernet(key)

        data = {
            "student_name": student_name,
            "roll_no": roll_no,
            "exam_name": exam_name,
            "problem_statement": problem_statement,
            "language": language,
            "code_content": code_content
        }

        json_str = json.dumps(data)
        encrypted_data = cipher.encrypt(json_str.encode())

        red_canvas.configure(fg_color='transparent')
        yellow_canvas.configure(fg_color='transparent')
        green_canvas.configure(fg_color='green')

        with open(file_path, "wb") as f:  
            f.write(encrypted_data)

        file_name = file_path.split("/")[-1]
        db_helper.store_key(file_name, key)

        threading.Thread(target=reset_green_light, daemon=True).start()

        print("Encrypted data saved in:", file_path)

        entry_name.delete(0, "end")
        entry_roll.delete(0, "end")
        entry_exam.delete(0, "end")
        textbox_problem.delete("1.0", "end")
        uploaded_file_label.configure(text="No file selected", text_color="grey", font=('serif', 12, 'normal'))
        code_file_path = "No file selected"

def open_mcd_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("MetaCode Files", "*.mcd")]
    )
    if file_path:
        with open(file_path, "rb") as f: 
            encrypted_data = f.read()

        key_list = db_helper.get_key(file_path.split('/')[-1])
        successful_decryptions = []

        if not key_list:
            display_error.configure(text="", text_color="red")
            display_error.configure(text="Failed to fetch data")
            return

        for key in key_list:
            try:
                cipher = Fernet(key[0])
                decrypted_data = cipher.decrypt(encrypted_data)
                data = json.loads(decrypted_data.decode())
                successful_decryptions.append(data)
            except Exception:
                continue

        if not successful_decryptions: 
            display_error.configure(text="", text_color="red")
            display_error.configure(text="Failed to fetch data")
            return

        data = successful_decryptions[0]

        name_display.configure(text=data.get("student_name", ""))
        roll_display.configure(text=data.get("roll_no", ""))
        exam_display.configure(text=data.get("exam_name", ""))

        problem_display.configure(state="normal")
        problem_display.delete("1.0", "end")
        problem_display.insert("1.0", data.get("problem_statement", ""))
        problem_display.configure(state="disabled")

        code_display.configure(state="normal")
        code_display.delete("1.0", "end")
        code_display.insert("1.0", data.get("code_content", ""))
        code_display.configure(state="disabled")

        language_display.configure(text=data.get("language", ""))

        clear_button.configure(state="normal")
        ask_ai_button.configure(state="normal")

        display_error.configure(text="", text_color="green")
        display_error.configure(text=f"Data loaded from: {file_path.split("/")[-1]}")

def clear_data():
    code_display.configure(state="normal")
    problem_display.configure(state="normal")
    output_box.configure(state="normal")

    name_display.configure(text="")
    roll_display.configure(text="")
    exam_display.configure(text="")
    problem_display.delete("1.0", "end")
    code_display.delete("1.0", "end")
    output_box.delete("1.0", "end")
    language_display.configure(text="")

    code_display.configure(state="disabled")
    problem_display.configure(state="disabled")
    ask_ai_button.configure(state="disabled")
    output_box.configure(state="disabled")
    clear_button.configure(state="disabled")
    

def is_connected(host="8.8.8.8", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error:
        return False

def ask_gemini():
    code_display.configure(state="normal")
    problem_display.configure(state="normal")
    output_box.configure(state="normal")

    output_box.delete("1.0", "end")

    if not is_connected():
        output_box.insert("1.0", "Please connect to internet")
        return

    code = code_display.get("1.0", "end")
    problem_stmt = problem_display.get("1.0", "end")

    prompt = f"Describe whether the given code {code} satisfies the problem statement {problem_stmt} within 100 words and lastly give marks out of 10 without any other suggestions"
    
    responce = model.generate_content(prompt)
    output_box.insert("1.0", responce.text)

    code_display.configure(state="disabled")
    problem_display.configure(state="disabled")
    output_box.configure(state="disabled")


# Main Window
root = ctk.CTk()
root.geometry('1250x760')
root.title("MetaCode - Secure Exam File System")
db_helper.create_db()

metacode_display = ctk.CTkFrame(root, width=300, height=100, border_color='black', border_width=2)
metacode_display.place(x=50, y=50)

red_canvas = ctk.CTkFrame(metacode_display, width=60, height=60, corner_radius=100, border_color='black', border_width=1)
red_label = ctk.CTkLabel(metacode_display, width=60, height=10, font=('arial', 11, 'bold'), text="Error")
red_canvas.place(x=30, y=10)
red_label.place(x=30, y=75)

yellow_canvas = ctk.CTkFrame(metacode_display, width=60, height=60, corner_radius=100, border_color='black', border_width=1)
yellow_label = ctk.CTkLabel(metacode_display, width=60, height=10, font=('arial', 11, 'bold'), text="In Progress")
yellow_canvas.place(x=120, y=10)
yellow_label.place(x=120, y=75)

green_canvas = ctk.CTkFrame(metacode_display, width=60, height=60, corner_radius=100, border_color='black', border_width=1)
green_label = ctk.CTkLabel(metacode_display, width=60, height=10, font=('arial', 11, 'bold'), text="Success")
green_canvas.place(x=210, y=10)
green_label.place(x=210, y=75)

# Frames
frame1_title_holder = ctk.CTkFrame(root, width=300, height=50, border_color='black', border_width=2)
frame1_title_holder.place(x=50, y=170)

frame1_title = ctk.CTkLabel(frame1_title_holder, width=280, height=40, text="Student Data Packager", font=('arial', 20, 'bold'))
frame1_title.place(x=10, y=5)

frame1 = ctk.CTkFrame(root, width=300, height=480, border_color='black', border_width=2)
frame1.place(x=50, y=230)

frame2_title_holder = ctk.CTkFrame(root, width=740, height=50, border_color='black', border_width=2)
frame2_title_holder.place(x=400, y=50)

frame2_title = ctk.CTkLabel(frame2_title_holder, width=720, height=40, text="Metadata and Code viewer & Evaluator", font=('arial', 20, 'bold'))
frame2_title.place(x=10, y=5)

frame2 = ctk.CTkFrame(root, width=800, height=600, border_color='black', border_width=2)
frame2.place(x=400, y=110)

theme_changer = ctk.CTkFrame(root, width=50, height=50, fg_color="#808080", border_color='black', border_width=2)
theme_changer.place(x=1150 , y=50)

theme_changer_label = ctk.CTkLabel(theme_changer, width=46, height=46, image=img2, text="")
theme_changer_label.place(x=2, y=2)
theme_changer_label.bind("<Button-1>", lambda e: change_theme())

# ---------------------------------------- Frame1 Widgets ----------------------------------------
btn_upload = ctk.CTkButton(frame1, width=260, height=30, text="Upload Code File", command=upload_code_file)
btn_upload.place(x=20, y=20)

uploaded_file_label = ctk.CTkLabel(frame1, width=260, height=25, text="No file selected", anchor="e", font=('serif', 12, 'normal'))
uploaded_file_label.place(x=20, y=50)

entry_name = ctk.CTkEntry(frame1, width=260, height=30, placeholder_text="Enter Student Name")
entry_name.place(x=20, y=90)

entry_name_err = ctk.CTkLabel(frame1, width=260, height=10, text="", font=('serif', 10, 'bold'), anchor='e', text_color="red")
entry_name_err.place(x=20, y=120)

entry_roll = ctk.CTkEntry(frame1, width=260, height=30, placeholder_text="Enter Roll Number")
entry_roll.place(x=20, y=140)

entry_roll_err = ctk.CTkLabel(frame1, width=260, height=10, text="", font=('serif', 10, 'bold'), anchor='e', text_color="red")
entry_roll_err.place(x=20, y=170)

entry_exam = ctk.CTkEntry(frame1, width=260, height=30, placeholder_text="Enter Exam Name")
entry_exam.place(x=20, y=190)

entry_exam_err = ctk.CTkLabel(frame1, width=260, height=10, text="", font=('serif', 10, 'bold'), anchor='e', text_color="red")
entry_exam_err.place(x=20, y=220)

problem_label = ctk.CTkLabel(frame1, width=260, height=25, text="Enter Problem Statement: ", anchor="w")
problem_label.place(x=20, y=240)

textbox_problem = ctk.CTkTextbox(frame1, height=120, width=260)
textbox_problem.place(x=20, y=265)

entry_problem_err = ctk.CTkLabel(frame1, width=260, height=10, text="", font=('serif', 10, 'bold'), anchor='e', text_color="red")
entry_problem_err.place(x=20, y=385)

btn_save = ctk.CTkButton(frame1, width=260, height=35, text="Save as .mcd File", command=save_mcd_file)
btn_save.place(x=20, y=420)



# ---------------------------------------- Frame2 Widgets ---------------------------------------- 
display_name = ctk.CTkFrame(frame2, width=300, height=30, border_color='black', border_width=1)
display_name.place(x=20, y=20)

name_display = ctk.CTkLabel(display_name, width=280, height=20, anchor="w", text="")
name_display.place(x=10, y=5)

display_roll = ctk.CTkFrame(frame2, width=100, height=30, border_color='black', border_width=1)
display_roll.place(x=330, y=20)

roll_display = ctk.CTkLabel(display_roll, width=80, height=20, anchor="w", text="")
roll_display.place(x=10, y=5)

display_exam = ctk.CTkFrame(frame2, width=230, height=30, border_color='black', border_width=1)
display_exam.place(x=550, y=120)

exam_display = ctk.CTkLabel(display_exam, width=160, height=20, anchor="w", text="")
exam_display.place(x=10, y=5)

mcd_btn_upload = ctk.CTkButton(frame2, width=165, height=30, text="Upload .mcd file", command=open_mcd_file)
mcd_btn_upload.place(x=615, y=20)

clear_button = ctk.CTkButton(frame2, width=165, height=30, text="Clear Data", command=clear_data)
clear_button.place(x=440, y=20)
clear_button.configure(state="disabled")

code_display = ctk.CTkTextbox(frame2, width=410, height=510, border_color='black', border_width=1)
code_display.place(x=20 , y=70)
code_display.configure(state="disabled")

display_problem = ctk.CTkFrame(frame2, width=340, height=130, border_color='black', border_width=1, fg_color="transparent")
display_problem.place(x=440, y=160)

problem_display_label = ctk.CTkLabel(display_problem, width=320, height=20, text="Problem Statement: ", anchor="w")
problem_display_label.place(x=10, y=5)

problem_display = ctk.CTkTextbox(display_problem, width=340, height=100, border_color='black', border_width=1)
problem_display.place(x=0, y=30)
problem_display.configure(state="disabled")

display_language = ctk.CTkFrame(frame2, width=100, height=30, border_color='black', border_width=1)
display_language.place(x=440, y=120)

language_display = ctk.CTkLabel(display_language, width=80, height=20, text="", anchor="w")
language_display.place(x=10, y=5)

ask_ai_button = ctk.CTkButton(frame2, width=340, height=30, text="Ask Gemini to Evaluate", command=ask_gemini)
ask_ai_button.place(x=440, y=320)
ask_ai_button.configure(state="disabled")

display_output = ctk.CTkFrame(frame2, width=340, height=220, border_color='black', border_width=1, fg_color="transparent")
display_output.place(x=440, y=360)

output_label = ctk.CTkLabel(display_output, width=320, height=20, text="Output: ", anchor="w")
output_label.place(x=10, y=5)

output_box = ctk.CTkTextbox(display_output, width=340, height=190, border_color='black', border_width=1)
output_box.place(x=0, y=30)
output_box.configure(state="disabled")

error_tab = ctk.CTkFrame(frame2, width=310, height=40, border_color='black', border_width=1)
error_tab.place(x=470, y=70)

display_error = ctk.CTkLabel(error_tab, width=300, height=30, text="", anchor='w')
display_error.place(x=5, y=5)

copy_code = ctk.CTkLabel(frame2, width=30, height=30, text="", image=copy_img)
copy_code.place(x=430, y=75)
copy_code.bind("<Button-1>", lambda e: copy_text())

# Window Settings
root.resizable(False, False)
root.mainloop()