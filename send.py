import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

# Settings
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
FOLDER_PATH = "mathweek2"                                 # the onlything we need to change now!
SUBJECT_TEMPLATE = "Feedback on your {0} Assignment {1}"
WC = FOLDER_PATH[-1] #weekcode

def get_module_from_filename(filename):
    """Helper to get the Subject Name from the file extension"""
    if filename.endswith(f"_p{WC}.ipynb") or filename.endswith(f"_p{WC}"):
        return "Python"
    elif filename.endswith(f"_m{WC}.pdf") or filename.endswith(f"_m{WC}"):
        return "Math"
    return None

def extract_student_email(filename, module):
    """Helper to get the Student Email"""
    parts = filename.split("_m{WC}")[0] if module == "Math" else filename.split("_p{WC}.ipynb")[0]
    return parts

def send_feedback():
    """Helper to send email for each file in directory"""
    counter = 0
    for file in os.listdir(FOLDER_PATH):
        if not (file.endswith(f"_p{WC}.ipynb") or file.endswith(f"_m{WC}.pdf") or file.endswith(f"_p{WC}") or file.endswith(f"_m{WC}")):
            continue

        full_path = os.path.join(FOLDER_PATH, file)
        module = get_module_from_filename(file)
        student_base = extract_student_email(file, module)
        student_email = f"{student_base}@gmail.com".lower()
        if module == "Math":
            student_email = "".join(student_email.split(f"_m{WC}.pdf")) if f"_m{WC}.pdf" in student_email else student_email
        elif module == "Python":
            student_email = "".join(student_email.split(f"_p{WC}.ipynb")) if f"_p{WC}.ipynb" in student_email else student_email

        msg = EmailMessage()
        msg["Subject"] = SUBJECT_TEMPLATE.format(module, WC)
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = student_email
        msg.set_content(f"Dear student,\n\nPlease find attached your feedback for {module} Assignment {WC}.\n\nBest,\nYour Instructor")

        # This will add the attachment
        with open(full_path, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(full_path)
            msg.add_attachment(file_data, maintype="application", subtype="octet-stream", filename=file_name)

        # This will send the email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
            print(f"Sent to {student_email}")
            counter = counter + 1
    print(f"\n\n{counter} items sent.")

if __name__ == "__main__":
    send_feedback()

# https://myaccount.google.com
# https://myaccount.google.com/apppasswords