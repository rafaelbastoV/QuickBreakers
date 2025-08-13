import os
import time

def verify_folder(folder):
    last_files = set()
    c = 0
    while True:
        current_files = set(os.listdir(folder))

        #Check if there is a new file
        new_files = current_files - last_files

        if new_files and c==1:
            print("New files found")
            for file in new_files:
                print(file)

                file_path = os.path.join(folder, file)
                link = "start chrome file:///" + file_path
                os.system(link)

        last_files = current_files

        #Stops for 5 seconds before verifying again
        time.sleep(5)
        print("aaa")
        c = 1

user = os.getlogin()
folder = rf"C:\Users\{user}\AppData\Roaming\.minecraft\screenshots"
verify_folder(folder)