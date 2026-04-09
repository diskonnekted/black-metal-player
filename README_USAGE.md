# 🎸 Black Metal Music Catalog - Panduan Penggunaan

## ✅ Instalasi Selesai!

Semua komponen yang diperlukan sudah berhasil diinstall:

- ✅ OVOS Core 2.1.1
- ✅ OVOS Workshop 0.0.16a48
- ✅ OVOS Audio 1.2.0
- ✅ Black Metal Skill (ovos-skill-trve-kvlt)
- ✅ yt-dlp (YouTube playback)
- ✅ Semua dependencies

---

## 🚀 Cara Menjalankan Aplikasi

### **Mode 1: GUI Application (RECOMMENDED - Paling Keren!) 🎨**

```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
./black-metal.sh gui
```

atau

```bash
./run-gui.sh
```

**Fitur GUI:**
- ✅ Tema Black Metal yang keren (hitam & merah darah)
- ✅ Search interface dengan autocomplete
- ✅ Display track dengan thumbnail
- ✅ Track details panel
- ✅ Generate random mix
- ✅ Player controls (play, pause, next, previous)
- ✅ Volume control
- ✅ Activity log
- ✅ Database info
- ✅ Open track URL di browser

### **Mode 2: Interactive Test (Terminal)**

```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
source venv/bin/activate
python test_interactive.py
```

Kemudian masukkan nama band/artist yang ingin dicari:
- `burzum` - Cari lagu-lagu Burzum
- `xasthur` - Cari lagu-lagu Xasthur
- `mayhem` - Cari lagu-lagu Mayhem
- `darkthrone` - Cari lagu-lagu Darkthrone
- `black metal` - Putar mix acak Black Metal
- `quit` - Keluar

### **Mode 2: Interactive Test (Terminal)**

```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
source venv/bin/activate
python test_interactive.py
```

### **Mode 3: Full OVOS Services (Untuk production)**

```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
./run_ovos.sh
```

Script ini akan menjalankan:
- OVOS Message Bus (port 8181)
- OVOS Core (skill engine)
- OVOS Audio Player (OCP)

---

## 📊 Database Black Metal

Aplikasi ini memiliki database dengan **172,000+ lagu Black Metal** dari YouTube, termasuk:

### Band-band Populer yang Tersedia:
- Burzum (12+ tracks)
- Mayhem (14+ tracks)
- Xasthur (2+ tracks)
- Darkthrone
- Immortal
- Emperor
- Dimmu Borgir
- Dan ratusan band lainnya!

### Fitur Pencarian:
1. **By Artist** - Ketik nama band/artist
2. **By Album** - Ketik nama album (tambahkan "album" di belakang)
3. **By Song** - Ketik nama lagu
4. **Black Metal Mix** - Ketik "black metal" untuk mix acak

---

## 📁 Struktur File

```
/home/orion/Dokumen/bm/skill-trve-kvlt/
├── __init__.py              # Main skill code
├── setup.py                 # Package configuration
├── requirements.txt         # Dependencies
├── bootstrap.json          # Database Black Metal (172K+ tracks)
├── test_interactive.py     # 🎯 Test script (USE THIS!)
├── run_ovos.sh             # Full OVOS launcher
├── venv/                   # Python virtual environment
└── README_USAGE.md         # 📖 This file
```

---

## 🎵 Cara Menggunakan

### **Contoh Search:**

```
Enter search query: burzum

✓ Found 12 result(s)!

1. Burzum - Stemmen Fra Tarnet
   URL: youtube//https://youtube.com/watch?v=Ce7PVdN4rWU
   Score: 45
   Thumbnail: https://i.ytimg.com/vi/Ce7PVdN4rWU/hqdefault.jpg

2. Burzum - Dunkelheit
   URL: youtube//https://youtube.com/watch?v=DPyOhP1GTRQ
   ...
```

### **Playlist Mix:**

```
Enter search query: black metal

✓ Found 5 result(s)!

1. Black Metal Mix 1
   Playlist with 100 tracks
   Score: 15
```

---

## 🔧 Troubleshooting

### **Problem: "Module not found"**
```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
source venv/bin/activate
```
Pastikan virtual environment sudah diaktifkan!

### **Problem: Database tidak ada**
Database otomatis di-download dari GitHub saat pertama kali skill diinisialisasi.

### **Problem: Error saat search**
Pastikan koneksi internet aktif (untuk download database bootstrap.json).

---

## 🌐 Integrasi dengan OpenVoiceOS

Jika Anda ingin menggunakan skill ini dengan OVOS penuh (dengan voice commands):

1. **Install OVOS lengkap** menggunakan installer:
```bash
sudo sh -c "$(curl -fsSL https://raw.githubusercontent.com/OpenVoiceOS/ovos-installer/main/installer.sh)"
```

2. **Install skill ini ke OVOS**:
```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
pip install -e .
```

3. **Voice Commands**:
   - "Hey Mycroft, open black metal menu"
   - "Hey Mycroft, play black metal"
   - "Hey Mycroft, play Burzum"

---

## 📝 Catatan Teknis

### Entry Point:
```
skill-trve-kvlt.jarbasai = skill_trve_kvlt:BlackMetalSkill
```

### Database Source:
- Bootstrap JSON: https://github.com/JarBasSkills/skill-trve-kvlt/raw/dev/bootstrap.json
- Auto-sync setiap 1-24 jam (random interval)

### YouTube Playback:
- Menggunakan yt-dlp untuk extract stream URL
- OCP (OpenVoiceOS Common Play) untuk playback management
- Support audio-only playback dari video YouTube

---

## 🤘 Enjoy Black Metal!

Aplikasi siap digunakan! Stay trve, stay kvlt! 🤘🔥

---

**Dibuat:** 9 April 2026
**Versi:** 0.0.1
**Author:** JarbasAi
**License:** Apache-2.0
