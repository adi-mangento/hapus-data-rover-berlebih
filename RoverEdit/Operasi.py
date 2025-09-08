import datetime as dt

def create_pos(path):
    try:
        with open('olah.temp','w',encoding='utf-8') as file:
            baca_file = open(path,'r',encoding='utf-8')
            content = baca_file.readlines()
            baca_file.close()
            header = content[0:10] 
            body = content[10:]
            body.reverse() #balik urutan list
            file.writelines(body)
            return header
        
    except FileNotFoundError:
        print("File tidak berhasil dibuat")


def update_pos():
    try:
        file1 = open('olah.temp','r')
        content=file1.readlines()
        file1.close()
        waktu_baru = dt.datetime(2025,12,31,23,59,59)
        ls = []
        for b in content:
            b_break = b.split()
            tanggal_split = b_break[0].split("/")
            waktu_split = b_break[1].split(":")
            tahun = int(tanggal_split[0])
            bulan = int(tanggal_split[1])
            tanggal = int(tanggal_split[2])
            jam = int(waktu_split[0])
            menit = int(waktu_split[1])
            detik_float = float(waktu_split[2])
            detik_int = int(detik_float)  # Ambil bagian detik sebagai integer
            mikrosekon = int((detik_float - detik_int) * 1_000_000) # Hitung mikrosekon, ambil bagian desimal dari detik
            waktu_lama = dt.datetime(tahun,bulan,tanggal,jam,menit,detik_int,mikrosekon)
            selisih = waktu_baru-waktu_lama
            if selisih.total_seconds() <= 0.05:
                continue
            data_str = b
            waktu_baru = waktu_lama
            ls.append(data_str)
        ls.reverse()
        return ls
                
    except:
        print("File baru.pos tidak ditemukan")


def gabung_file(header,body):
    try:
        with open('baru.pos','w',encoding='utf-8') as file:
            file.writelines(header)
            file.writelines(body)
    except:
        print("File baru.pos tidak berhasil dibuat")


if __name__ == "__main__":
    path = '\\S_MinionPRW_raw_20250801004215_RINEX_3_03\\S_MinionPRW_raw_20250801004215_events (3).pos'
    header = create_pos(path)
    body = update_pos()
    gabung_file(header,body)