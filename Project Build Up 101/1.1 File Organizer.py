from pathlib import Path
import shutil


EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".md"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".cpp"]
}

while True:
    Folder_Sort = input("Input the destination of the folder thats to be sorted.")
    Folder_Sort = Path(Folder_Sort)
    if Folder_Sort.exists() and Folder_Sort.is_dir():
        break
    print ("Folder Does Not Exist..... Try Again....")

Choices = ['A','B','C']
Choice = ''
while Choice not in Choices:
    Choice = input("Choose: \n(A) Sort files inside current folder\n(B) Sort files inside different existing folder\n(C) Make a new folder to sort.").upper().strip()

match Choice:
    case "A":
        Destination = Folder_Sort
    case "B":
        while True:
            Destination = input("Input the destination to store sorted files in")
            Destination = Path(Destination)
            if Destination.exists() and Destination.is_dir():
                break
            print("Folder Does Not Exist.... Try Again....")
    case "C":
        while True:
            Destination = Path(input("Name of your folder: "))
            Destination.mkdir(parents=True, exist_ok=True)
            break

for category in EXTENSION_MAP:
    (Destination/category).mkdir(exist_ok=True)

skipped = []

for f in Folder_Sort.iterdir():
    if not f.is_file():
        continue

    for category, extensions in EXTENSION_MAP.items():
        if f.suffix.lower() in extensions:
            destination = Destination/category/f.name
            if destination.exists():
                skipped.append(f.name)
            else:
                shutil.move(f, destination)
            break

print("These files already existed inside the folder so couldn't sort")
print(skipped)




            




