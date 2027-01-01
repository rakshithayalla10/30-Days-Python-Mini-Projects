import hashlib
file_path = input("Enter file path: ").strip().strip('"')
try:
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)
            if not data:
                break
            sha256.update(data)
    print("\nFile Integrity Check")
    print("SHA-256 Hash:", sha256.hexdigest())
    print("File checked successfully!")
except FileNotFoundError:
    print("Error: File not found!")
except Exception as error:
    print("Error:", error)
