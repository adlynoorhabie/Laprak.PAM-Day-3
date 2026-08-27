Nama = input("Masukkan nama mahasiswa: ")
Score = int(input("Masukkan nilainya: ")) 

if(Score >= 90):
    print(f"Grade {Nama} adalah A")
elif(Score >= 80):     
    print(f"Grade {Nama} adalah B") 
elif(Score >= 70):
    print(f"Grade {Nama} adalah C")
elif(Score >= 60):
    print(f"Grade {Nama} adalah D")
else:
    print(f"Grade {Nama} adalah E")

output = f"Nama: {Nama}, Nilai: {Score}, Grade: "
if(Score >= 90):
    output += "A"
elif(Score >= 80):
    output += "B"
elif(Score >= 70):
    output += "C"
elif(Score >= 60):
    output += "D"
else:
    output += "E"

