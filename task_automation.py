import os
import shutil
import re
import requests

def move_jpg_files():
    source_folder = input("Enter source folder path: ")
    destination_folder = input("Enter destination folder path: ")

    os.makedirs(destination_folder, exist_ok=True)

    count = 0
    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            shutil.move(os.path.join(source_folder, file),
                        os.path.join(destination_folder, file))
            print(f"Moved: {file}")
            count += 1

    print(f"✅ {count} JPG files moved successfully!\n")

def extract_emails():
    input_file = input("Enter input text file name (e.g., sample.txt): ")
    output_file = "emails.txt"

    with open(input_file, "r") as f:
        text = f.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)

    with open(output_file, "w") as f:
        for email in emails:
            f.write(email + "\n")

    print(f"✅ Extracted {len(emails)} emails and saved to {output_file}\n")

def scrape_web_title():
    url = input("Enter website URL (e.g., https://www.example.com): ")
    response = requests.get(url)
    html = response.text

    match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
    if match:
        title = match.group(1)
        with open("web_title.txt", "w") as f:
            f.write(title)
        print(f"✅ Page Title Saved: {title}\n")
    else:
        print("❌ No title found.\n")

# === Main Menu ===
while True:
    print("=== Task Automation Menu ===")
    print("1. Move all JPG files to another folder")
    print("2. Extract all email addresses from a text file")
    print("3. Scrape webpage title and save it")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        move_jpg_files()
    elif choice == "2":
        extract_emails()
    elif choice == "3":
        scrape_web_title()
    elif choice == "4":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.\n")
