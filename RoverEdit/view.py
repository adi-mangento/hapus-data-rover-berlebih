from . import Operasi
from .Database import template

def create_console(path):
    Operasi.create_pos(path)

def update_console(path):
    header = Operasi.create_pos(path)
    body = Operasi.update_pos()
    Operasi.gabung_file(header,body)
    print("File baru.pos berhasil dibuat")