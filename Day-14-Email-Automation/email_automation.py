import os
try:
    import resend  # type: ignore[import-not-found]
except ImportError:
    print("The 'resend' package is not installed. Run: py -m pip install resend")
    raise SystemExit(1)
try:
    from dotenv import load_dotenv  # type: ignore[import-not-found]
except ImportError:
    print("The 'python-dotenv' package is not installed. Run: py -m pip install python-dotenv")
    raise SystemExit(1)
folder = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(folder, ".env"))
resend.api_key = os.getenv("RESEND_API_KEY")
if not resend.api_key:
    print("API key not found!")
    exit()
print("API loaded successfully!")
receiver = input("Enter receiver email: ")
subject = input("Enter email subject: ")
message = input("Enter your message: ")
try:
    result = resend.Emails.send({
        "from": "Python Project <onboarding@resend.dev>",
        "to": [receiver],
        "subject": subject,
        "text": message
    })
    print("\nEmail sent successfully!")
    print("Email ID:", result["id"])
except Exception as error:
    print("\nEmail sending failed:", error)
