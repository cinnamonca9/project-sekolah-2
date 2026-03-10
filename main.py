nama = input("Masukkan nama pembeli: ")
harga_sepatu = int(input("Masukkan harga sepatu: "))

if harga_sepatu >= 500000:
    diskon = harga_sepatu * 0.30
elif harga_sepatu >= 300000:
    diskon = harga_sepatu * 0.20
elif harga_sepatu >= 150000:
    diskon = harga_sepatu * 0.10
else:
    diskon = 30000

total_bayar = harga_sepatu - diskon

print("\n--- STRUK PEMBELIAN SEPATU ---")
print("Nama Pembeli  :", nama)
print("Harga Sepatu :", harga_sepatu)
print("Diskon       :", int(diskon))
print("Total Bayar  :", int(total_bayar))