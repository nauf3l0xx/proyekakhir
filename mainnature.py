import discord
import json
import os
# Mengimport fungsi dari bot_logic.py (SUDAH TERMASUK cek_toko)
from bot_logic import dapatkan_tantangan, dapatkan_pengingat, cek_aksi_ekolog, cek_toko

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# --- FUNGSI PEMBANTU DATABASE ---
def muat_poin():
    if not os.path.exists('poin_u ser.json') or os.stat('poin_user.json').st_size == 0:
        return {}
    with open('poin_user.json', 'r') as f:
        return json.load(f)

def simpan_poin(data):
    with open('poin_user.json', 'w') as f:
        json.dump(data, f, indent=4)

# --- EVENT BOT NYALA ---
@client.event
async def on_ready():
    print(f'Kita telah masuk sebagai {client.user}')

# --- EVENT PESAN MASUK ---
@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # 1. FITUR PERKENALAN (Nice Nature Version)
    if message.content.startswith('$info') or message.content.startswith('$help'):
        deskripsi = (
            "👋 **oh, hello there. I'm Nice Nature. Nice to meet you. Don't worry, aku bisa pakai bahasa indo juga.**\n\n"
            "🌱 **My purpose?** So, I was pretty much made to help you guys tackle climate change through just, you know, small everyday actions. I’m no miracle worker, but our little habits can actually help save the planet.\n\n"
            "🛠️ **Heres my command list:**\n"
            "🔹 `$challenge` - take a random challenge for the day.\n"
            "🔹 `$catat [aksi]` - Report your action (example: `$catat bawa tumblr`) untuk dapat Eko-Poin.\n"
            "🔹 `$poin` - Cek total poin kontribusimu for the environment.\n"
            "🔹 `$toko` - Lihat daftar barang yang bisa kamu beli.\n"
            "🔹 `$beli [nama]` - Tukar poinmu dengan barang toko.\n"
            "🔹 `$reminder` - Get random tips every night to save energy.\n\n"
            "Alright, let's do our part and cut down on carbon emissions, okay? Just for the sake of the planet's future... and, well, for us, too. 🌍✨"
        )
        await message.channel.send(deskripsi)

    # 2. FITUR ECO-CHALLENGE
    elif message.content.startswith('$challenge'):
        tantangan = dapatkan_tantangan()
        await message.channel.send(f"🎯 **[DAILY ECO-CHALLENGE!]**\n{tantangan}")

    # 3. FITUR ECO-REMINDER
    elif message.content.startswith('$reminder'):
        pengingat = dapatkan_pengingat()
        await message.channel.send(f"🌙 **[ECO-REMINDER!]**\n{pengingat}")

    # 4. FITUR EKO-LOG (PENCATATAN AKSI)
    elif message.content.startswith('$catat '):
        aksi_user = message.content[7:]
        poin_didapat, respons = cek_aksi_ekolog(aksi_user)
        
        if poin_didapat > 0:
            user_id = str(message.author.id)
            user_name = str(message.author)
            
            data_poin = muat_poin()
            if user_id not in data_poin:
                data_poin[user_id] = {"nama": user_name, "poin": 0}
            
            data_poin[user_id]["poin"] += poin_didapat
            simpan_poin(data_poin)
            
        await message.channel.send(f"Halo {message.author.mention}! {respons}")

    # 5. FITUR CEK POIN
    elif message.content.startswith('$poin'):
        user_id = str(message.author.id)
        data_poin = muat_poin()
        
        if user_id in data_poin:
            total = data_poin[user_id]["poin"]
            await message.channel.send(f"🌱 Your total Eco point right now: **{total} Poin**. Well.. thats pretty great. keep it up.")
        else:
            await message.channel.send(f"🍁 You have no Eco point, yet. Just a little effort wont hurt, right? write it down with `$catat [aksi]`.")

    # 6. FITUR DAFTAR TOKO
    elif message.content.startswith('$toko'):
        menu_toko = (
            "🏪 **Nice Nature Mini Shop**\n"
            "Exchange your poins with..whatever you want from below here:\n\n"
            "🔹 `$beli daun` - Harga: **50 Poin** (Stiker pixel daun kecil berguguran 🍃)\n"
            "🔹 `$beli awan` - Harga: **100 Poin** (Stiker awan mendung santai ☁️)\n"
            "🔹 `$beli tunas` - Harga: **150 Poin** (Badge profil tunas hijau mini 🌱)\n"
            "🔹 `$beli tema` - Harga: **200 Poin** (Tema warna hijau eksklusif untuk bot 🎨)\n\n"
            "How to buy: Type `$beli [nama_barang]`"
        )
        await message.channel.send(menu_toko)

    # 7. FITUR BELI ITEM (DENGAN PENGURANGAN POIN & FEEDBACK NYATA)
    elif message.content.startswith('$beli '):
        item_beli = message.content[6:].strip().lower()
        harga, deskripsi = cek_toko(item_beli)
        
        if harga is None:
            await message.channel.send("❌ Item not found. Coba ketik `$toko` buat cek barang yang ada.")
        else:
            user_id = str(message.author.id)
            data_poin = muat_poin()
            
            if user_id in data_poin and data_poin[user_id]["poin"] >= harga:
                # DI SINI PROSES PENGURANGANNYA KAK:
                data_poin[user_id]["poin"] -= harga 
                simpan_poin(data_poin)
                
                await message.channel.send(
                    f"🎉 **You successfully bought this product!**\n"
                    f"Kamu berhasil menukar **{harga} poin** dengan **{item_beli}** ({deskripsi}). Nice job.."
                )
            else:
                poin_sekarang = data_poin[user_id]["poin"] if user_id in data_poin else 0
                await message.channel.send(
                    f"⚠️ **Transaction failed.**\n"
                    f"Your poins aren't enough to buy **{item_beli}**. Harganya {harga} poin, sedangkan poinmu cuma ada {poin_sekarang}. Try taking more challenges, okay..?"
                )

# JALANKAN BOT (Ganti token di bawah dengan token bot asli kamu)
client.run("TOKEN")