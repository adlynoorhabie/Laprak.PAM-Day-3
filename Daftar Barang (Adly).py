Daftar_Barang = [] 

print("=== PROGRAM PENCATAT BARANG ===") 

Jumlah = int(input("Berapa barang yang ingin kamu catat? ")) 

for i in range(Jumlah): 
    Barang = input("Masukkan nama barang ke-{}: ".format(i + 1)) 
    Daftar_Barang.append(Barang)    

print("\n=== DAFTAR BARANG ===")

for Barang in Daftar_Barang: 
    if len(Barang) > 5: 
        print("Barang: {} (Panjang nama barang lebih dari 5 karakter)".format(Barang))
    else:
        print("Barang: {} (Panjang nama barang 5 karakter atau kurang)".format(Barang))

print(f"Total: {len(Daftar_Barang)} Barang.") 