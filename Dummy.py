import datetime as dt


def create_pos(path):
    try:
        with open('temp.txt','w',encoding='utf-8') as file:
            baca_file = open(path,'r',encoding='utf-8')
            content = baca_file.readlines()
            baca_file.close()
            del content[0:10] #hapus content dari baris awal sampai header kyk gpst longitude dll
            #content.reverse() #balik urutan list
            file.writelines(content)
        
    except FileNotFoundError:
        print("File tidak berhasil dibuat")

def update_pos():
    with open('temp1.txt','w',encoding='utf-8') as file:
        with open('temp.txt','r') as file1:
            content = file1.readlines()
            # Ambil waktu dari baris pertama untuk inisialisasi
            b_break = content[0].split()
            tanggal_split = b_break[0].split("/")
            waktu_split = b_break[1].split(":")
            tahun = int(tanggal_split[0])
            bulan = int(tanggal_split[1])
            tanggal = int(tanggal_split[2])
            jam = int(waktu_split[0])
            menit = int(waktu_split[1])
            detik_utuh = waktu_split[2]
            detik_split = detik_utuh.split(".")
            detik_ajah = int(detik_split[0])
            mikrosekon = int(detik_split[1])
            waktu_atas = dt.datetime(tahun,bulan,tanggal,jam,menit,detik_ajah,mikrosekon)
            # Loop mulai dari baris kedua
            for b in content[1:]:
                b_break = b.split()
                tanggal_split = b_break[0].split("/")
                waktu_split = b_break[1].split(":")
                tahun = int(tanggal_split[0])
                bulan = int(tanggal_split[1])
                tanggal = int(tanggal_split[2])
                jam = int(waktu_split[0])
                menit = int(waktu_split[1])
                detik_utuh = waktu_split[2]
                detik_split = detik_utuh.split(".")
                detik_ajah = int(detik_split[0])
                mikrosekon = int(detik_split[1])
                waktu_sekarang = dt.datetime(tahun,bulan,tanggal,jam,menit,detik_ajah,mikrosekon)
                selisih = waktu_sekarang - waktu_atas
                file.write(f'{selisih.total_seconds():.6f}\n')
                waktu_atas = waktu_sekarang

if __name__ == "__main__":
      path = input("Masukan path file 25o: ")
      create_pos(path)
      update_pos()