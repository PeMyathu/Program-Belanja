harga = {"Buku": 30000, "Pensil": 10000, "Tas": 80000}
for i, (k, v) in enumerate(harga.items(), start = 1):
	print(f"{i}. {k}: {v}")
print("Format:{Nama barang} {Kuantitas}. Perintah end untuk mengakhiri")
total = 0
belanjaan = {nama : 0 for nama in harga}
def minta_perintah(harga):
	while True:
		test = input("Masukkan Belanjaan: ").capitalize().split()
		if len(test)>2:
			print("Format salah")
			continue
		if len(test) == 0:
			print("Input tidak boleh kosong")
			continue
		if test[0] not in harga and test[0] != "End":
			print("Perintah tidak dikenali")
			continue
		if test[0] == "End":
			return "End", 0
		try:
			jumlah = int(test[1])
			if jumlah<=0:
				print("Kuantitas invalid")
				continue
		except (ValueError, IndexError):
			print("Kuantitas salah")
			continue
		return test[0], jumlah
perintah = minta_perintah(harga)
while perintah[0] != "End":
	total += perintah[1] * harga[perintah[0]]
	belanjaan[perintah[0]] += perintah[1]
	print(f"Total belanjaan saat ini: Rp{total:,.0f}")
	perintah = minta_perintah(harga)
print("")
for i, jumlah in belanjaan.items():
	if jumlah > 0:
		print(f"{i} × {belanjaan[i]} = Rp{harga[i] * belanjaan[i]:,.0f}")
print("")
print(f"Total belanjaan: Rp{total:,.0f}")
if total >= 100000:
	diskon = total*0.1
else:
	diskon = 0
total -= diskon
print(f"Diskon: Rp{diskon:,.0f}")
print(f"Total Akhir: Rp{total:,.0f}")