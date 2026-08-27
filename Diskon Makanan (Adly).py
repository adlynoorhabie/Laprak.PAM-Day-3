print("=== PROGRAM KASIR KANTIN ===") 

price = int(input("Masukkan harga makanan: ")) 
Total = int(input("Masukkan jumlah porsi: ")) 

Total_Bayar = price * Total

if Total_Bayar > 20000: 
    potongan = Total_Bayar * 10/100 
    Total_Bayar = Total_Bayar - potongan 
    print("Selamat! Anda mendapatkan diskon 10%") 
else:
    print("Maaf, Anda tidak mendapatkan diskon")

print("Total Bayar: Rp", Total_Bayar)