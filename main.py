import os
import RoverEdit
print(os.name)


if __name__ == "__main__":
    while True:
        operating_system = os.name
        match operating_system:
            case "nt": os.system("cls")
            case 'posix' : os.system('clear')
        print("PROGRAM MENGHAPUS ROVER BERLEBIH".center(70,"="))
        print("Hapus berdasarkan selisih detik".center(70," "))
        PATH = input(f"""Masukan path filenya 
Contoh : /../...25o
Path : """)
        print("=".center(70,"="))
        RoverEdit.create_console(PATH) #baca file 25o
        RoverEdit.update_console(PATH)
        isDone = input('Program berakhir (y/n): ')
        if isDone == 'y':
            break