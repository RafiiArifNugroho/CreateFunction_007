try:
    suhu = float(input("Inputkan Besaran suhu :"))
except ValueError as e:
    print("error :", e)
    exit()

format_suhu = input("Format suhu (c/f/k) :")
konversi_suhu = input("Konversi suhu (c/f/k) :")
hasil = ""

# proses
# x adalah suhu
# y adalah format suhu
# z adalah konversi suhu
def konversi_Suhu(x, y, z):
    global hasil



# proses
# x adalah suhu
# y adalah format suhu
# z adalah konversi suhu
def konversi_Suhu(x, y, z):
    #cek kondisi untuk celcius ke fahrenheit
    if y == 'c' and z == 'f' :
        f = (9/5) * x + 32
        hasil = f'{f} {z.upper()}'
    #cek kondisi untuk celcius ke kelvin
    if y == 'c' and z == 'k' :
        k = x + 273.15
        hasil = f'{k} {z.upper()}'
    #cek kondisi untuk fahrenheit ke celcius
    elif y == 'f' and z == 'c' :
        c = (x - 32) * (5/9)
        hasil = f'{c} {z.upper()}'
    #cek kondisi untuk fahrenheit ke kelvin
    elif y == 'f' and z == 'k' :
        k = (5/9) * (x - 32) + 273.15
        hasil = f'{k} {z.upper()}'
    elif y == 'k' and z == 'f' :
        f = {x - 273.15} *(9/5) + 32
        hasil = f' {f}{z.upper()}'
    else :
        hasil = "konversi nilai tidak valid"

if(format_suhu == konversi_Suhu) :
    hasil = f'{suhu} {format_suhu.upper()}'
else :
    konversi_Suhu(suhu,format_suhu, konversi_Suhu) 



# output
    print(hasil)
  