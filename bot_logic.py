import random

# Daftar Tantangan Harian (Eco-Challenge)
tantangan_harian = [
    "Today, bring your own water bottle (tumblr) ya? saat keluar rumah. 🍼",
    "Challenge for the day: Jangan buang sisa makananmu. You.. should finish them. 🍽️",
    "Alright.. matikan AC/kipas angin if you went out of your room more than 15 minutes.🔌",
    "Today.. if you're going to a supermarket, pakai tas belanja kain..okay? 🛍️",
    "reduce tissue usage this day.. coba pakai sapu tangan atau dikeringkan biasa. 🧻"
]

# Daftar Pengingat Malam (Eco-Reminder)
pengingat_malam = [
    "Night reminder, okay.. so, Jangan lupa matikan lampu ruangan yang tidak dipake.. 💡",
    "unplug your devices charger if its already full.. ya? 🔌",
    "Pastikan keran air sudah tertutup rapat sebelum tidur so it wont go to waste. 🚰"
]

def dapatkan_tantangan():
    return random.choice(tantangan_harian)

def dapatkan_pengingat():
    return random.choice(pengingat_malam)

def cek_aksi_ekolog(teks):
    """Fungsi untuk mengecek kata kunci aksi dan menentukan poin"""
    teks = teks.lower()
    
    if "tumblr" in teks or "botol" in teks:
        return 10, "Thats pretty decent. With bringing your own bottle, kamu mengurangi sampah plastik sekali pakai. **+10 Eko-Poin.**"
    elif "habis" in teks or "makanan" in teks:
        return 15, "Great. Menghabiskan makanan mencegah terbentuknya gas metana di TPA. **+15 Eko-Poin.**"
    elif "matikan" in teks or "lampu" in teks or "listrik" in teks:
        return 5, "A simple one. Menghemat listrik berarti mengurangi emisi dari pembangkit batu bara. **+5 Eko-Poin.**"
    elif "belanja" in teks or "kantong" in teks:
        return 10, "Well..thats good too. Memakai kantong kain sangat membantu mengurangi limbah plastik mikro. **+10 Eko-Poin.**"
    elif "tisu" in teks or "saputangan" in teks:
        return 10, "Oh? uh, thats great. Reducing tissue means, kamu ikut serta menyelamatkan pohon di hutan dari penebangan. **+10 Eko-Poin.**"
    else:
        return 0, "Oh? uh.. action is not detected. try actions like 'tumblr', 'makanan', 'lampu', 'belanja', atau 'tisu'."
    
# Daftar Toko Eko-Poin (4 Items)
toko_items = {
    "daun": {"harga": 50, "deskripsi": "Stiker pixel daun kecil berguguran 🍃"},
    "awan": {"harga": 100, "deskripsi": "Stiker awan mendung santai ☁️"},
    "tunas": {"harga": 150, "deskripsi": "Badge profil tunas hijau mini 🌱"},
    "tema": {"harga": 200, "deskripsi": "Tema warna hijau eksklusif untuk bot 🎨"}
}

def cek_toko(item_nama):
    item_nama = item_nama.lower()
    if item_nama in toko_items:
        return toko_items[item_nama]["harga"], toko_items[item_nama]["deskripsi"]
    return None, None