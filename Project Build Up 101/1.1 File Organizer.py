from pathlib import Path
import shutil

def SortF():

    global Choice
    global MainF

    Counters = {
        'Images' : ImgC,
        'Audio' : AudC,
        'Video' : VidC,
        'Documents' : DocC
    }

    Choice = input("Input 'Y', If you would like sort everything inside a new folder. Else type 'N':    ").upper()
    while Choice!="Y" and Choice!="N":
        Choice = input("Error... Input 'Y' to sort inside a new folder, 'N' to sort inside current folder:  ")
 

    if Choice=="Y":

        NewF = Path(input("Paste new folder path to be sorted inside:   "))
        while not NewF.exists():
            NewF = Path(input("Please Paste correct file path:  "))

        for category, count in Counters.items():
            if count>0:
                F = NewF/category
                F.mkdir(exist_ok=True)

        for x in MainF.iterdir():
            if x.suffix in images:
                shutil.move(x, NewF/"Images")
            elif x.suffix in video:
                shutil.move(x, NewF/"Video")
            elif x.suffix in audio:
                shutil.move(x, NewF/"Audio")
            elif x.suffix in documents:
                shutil.move(x, NewF/"Documents")

    else:
        for category, count in Counters.items():
            if count>0:
                F = MainF/category
                F.mkdir(exist_ok=True)

        for x in MainF.iterdir():
            if x.suffix in images:
                shutil.move(x, MainF/"Images")
            elif x.suffix in video:
                shutil.move(x, MainF/"Video")
            elif x.suffix in audio:
                shutil.move(x, MainF/"Audio")
            elif x.suffix in documents:
                shutil.move(x, MainF/"Documents")

def SortS(file, suffix, count):

    global Choice
    global MainF


    if count>0:

        Choice = input(f"Input 'Y', If you would like sort {file} inside a new folder. Else type 'N':   ").upper()
        while Choice!="Y" and Choice!="N":
            Choice = input("Error... Input 'Y' to sort inside a new folder, 'N' to sort inside current folder:  ")

        if Choice=="Y":
            NewF = Path(input("Paste new folder path to be sorted inside:   "))
            while not NewF.exists():
                NewF = Path(input("Please Paste correct file path:  "))

            i = NewF/file
            i.mkdir(exist_ok=True)

            for x in MainF.iterdir():
                if x.suffix in suffix:
                    shutil.move(x, NewF/file)
        else:
            i = MainF/file
            i.mkdir(exist_ok=True)
            for x in MainF.iterdir():
                if x.suffix in suffix:
                    shutil.move(x, MainF/file)



images = {".jpg", ".jpeg", ".png", ".gif", ".jfif"}
documents = {".pdf", ".docx", ".txt"}
audio = {".mp3", ".wav", ".flac", ".m4a"}
video = {".mp4", ".mov", ".avi", ".mkv"}

MainF = Path(input("Paste folder path to be editted:    ").strip())

if MainF.exists():

    Choices = ("A", "B", "C")
    Choice = input("What would you like to do? \n\t A. Sort Whole Folder\n\t B. Sort Specified File type\n\t C. Files Count. A|B|C\n\tChoice:     ").upper()

    while Choice not in Choices:
        print("Invalid Choice")
        Choice = input("Error... \n\t A. Sort Whole Folder\n\t B. Sort Specified File type\n\t C. Files Count. A|B|C\n\tChoice:     ").upper()

    ImgC = 0
    DocC = 0
    AudC = 0
    VidC = 0
    folderC = 0

    for x in MainF.iterdir():
        if x.suffix in images:
            ImgC = ImgC + 1
        elif x.suffix in documents:
            DocC = DocC + 1
        elif x.suffix in audio:
            AudC = AudC + 1
        elif x.suffix in video:
            VidC = VidC + 1
        elif x.is_dir():
            folderC = folderC + 1

    match Choice:
        case "A":
            SortF()
        case "B":

            Choice = int(input('1. Sort Images\n2. Sort Documents\n3. Sort Videos\n4. Sort Audio\nChoice:   '))
            while Choice<1 or Choice>4:
                Choice = int(input('1. Sort Images\n2. Sort Documents\n3. Sort Videos\n4. Sort Audio\nChoice:   '))

            if Choice==1:
                a = "Images"
                b = images
                c = ImgC
            elif Choice==2:
                a = "Documents"
                b = documents
                c = DocC
            elif Choice==3:
                a = "Videos"
                b = video
                c = VidC
            else:
                a = "Aduio"
                b = audio
                c = AudC

            SortS(a,b,c)
        case "C":
            print(f"Image Files: {ImgC}\nDoc file: {DocC}\nAudio Files: {AudC}\nVideo Files: {VidC}\n\nTotal Files= {ImgC+DocC+AudC+VidC}")
            print(f"Total Sub-Folders: {folderC} ")


        



    

