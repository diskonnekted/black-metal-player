# 📱 Panduan Lengkap Akses dari Android

> **Tujuan:** Bisa search & play Black Metal music dari smartphone Android

---

## 🎯 **Ringkasan Cepat**

```
Komputer/Server (API)  →  WiFi Network  →  Android (Browser)
       ↓                                          ↓
  python api_server.py                    Buka: http://IP:5000
  (sediakan data)                         (interface web cantik)
```

---

## 🥇 **CARA 1: Via Web Browser (PALING MUDAH - RECOMMENDED)**

### **Apa yang Anda Dapatkan:**
✅ Interface web yang cantik & mobile-friendly
✅ Search band/artis dengan mudah
✅ Generate random mix
✅ Klik track → Langsung buka YouTube
✅ Bisa "Add to Home Screen" seperti aplikasi native

### **Setup di Komputer/Server:**

#### **Step 1: Pastikan API Server Terinstall**

```bash
cd /home/orion/Dokumen/bm/skill-trve-kvlt
source venv/bin/activate
pip install flask
```

#### **Step 2: Jalankan API Server**

```bash
python api_server.py --host 0.0.0.0 --port 5000
```

**Output yang diharapkan:**
```
============================================================
  🎸 Black Metal Music Catalog API Server
============================================================

  Host: 0.0.0.0
  Port: 5000
  Debug: False

  Endpoints:
    GET /              - API info
    GET /health         - Health check
    GET /search?query=X - Search tracks
    GET /mix?count=N    - Generate mix
    GET /info           - Database info

  Server running at: http://0.0.0.0:5000
  Press Ctrl+C to stop
============================================================
```

#### **Step 3: Cari IP Address Komputer**

```bash
# Cek IP
ip addr show | grep "inet "

# Atau lebih simple
hostname -I
```

**Output contoh:**
```
192.168.1.100 10.0.0.5
```

Gunakan IP yang `192.168.x.x` (ini IP lokal/WiFi)

---

### **Akses dari Android:**

#### **Step 1: Pastikan Satu Jaringan**

HP Android dan Komputer/Server **HARUS** terhubung ke WiFi yang sama.

#### **Step 2: Buka Browser di Android**

1. Buka Chrome/Firefox di Android
2. Ketik di address bar: `http://192.168.1.100:5000`
   (ganti dengan IP komputer Anda)

#### **Step 3: Interface Web Akan Muncul!**

Anda akan melihat:
```
┌──────────────────────────────┐
│   🎸 BLACK METAL             │
│   7,200+ Tracks • Search     │
├──────────────────────────────┤
│   [Search: burzum    ]       │
│   [🔍 Search]                │
├──────────────────────────────┤
│   [🔀 Generate Mix]          │
├──────────────────────────────┤
│                              │
│   Burzum - Dunkelheit        │
│   youtube.com/watch?v=...    │
│   [Score: 45]                │
│                              │
│   Burzum - Sverddans         │
│   youtube.com/watch?v=...    │
│   [Score: 45]                │
│                              │
└──────────────────────────────┘
```

#### **Step 4: Gunakan!**

- **Search:** Ketik nama band → Tap Search
- **Play:** Tap track → Otomatis buka YouTube
- **Mix:** Tap "Generate Mix" → Dapat 50 lagu random

---

### **💡 Pro Tip: Add to Home Screen (Seperti App Native)**

1. Di Chrome Android, tap menu (⋮)
2. Tap **"Add to Home screen"**
3. Beri nama: "Black Metal"
4. Tap **Add**

**Hasil:** Icon muncul di home screen seperti aplikasi biasa!

```
┌─────────────────┐
│ 🎸 Black Metal  │  ← Icon di home screen
└─────────────────┘
```

---

## 🥈 **CARA 2: Dari Internet (Server Online)**

### **Jika Ingin Akses dari Mana Saja (Tidak Harus Satu WiFi)**

#### **Opsi A: Deploy ke Server Ubuntu Online**

**Step 1: Setup di Server**

```bash
# SSH ke server
ssh user@your-server-ip

# Install & setup
sudo apt update
sudo apt install -y python3 python3-pip python3-venv git

git clone https://github.com/diskonnekted/black-metal-player.git
cd black-metal-player
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install flask ahocorasick_ner yt-dlp

# Jalankan server
python api_server.py --host 0.0.0.0 --port 5000
```

**Step 2: Setup Firewall**

```bash
# Buka port 5000
sudo ufw allow 5000/tcp
sudo ufw reload
```

**Step 3: Akses dari Android**

Dari mana saja (tidak harus WiFi):
```
http://[IP-SERVER]:5000
```

Contoh: `http://123.45.67.89:5000`

---

#### **Opsi B: Pakai Ngrok (Gratis, Tanpa Setup Server)**

**Step 1: Install Ngrok di Komputer**

```bash
# Download
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz
tar -xvzf ngrok-v3-stable-linux-amd64.tgz
sudo mv ngrok /usr/local/bin/
```

**Step 2: Jalankan API Server**

```bash
cd black-metal-player
source venv/bin/activate
python api_server.py --host 127.0.0.1 --port 5000
```

**Step 3: Expose dengan Ngrok**

Terminal baru:
```bash
ngrok http 5000
```

**Output:**
```
Forwarding  https://abc123xyz.ngrok-free.app → http://localhost:5000
```

**Step 4: Akses dari Android**

Dari mana saja di dunia:
```
https://abc123xyz.ngrok-free.app
```

**Kelebihan:**
- ✅ Gratis
- ✅ Tidak perlu server online
- ✅ Bisa diakses dari mana saja
- ✅ HTTPS otomatis

**Kekurangan:**
- ✅ URL berubah setiap restart (versi gratis)
- ✅ Harus jalankan ngrok terus

---

## 🥉 **CARA 3: Aplikasi Android Native (Advanced)**

### **Jika Ingin Aplikasi .apk Sungguhan**

Ada 2 pendekatan:

---

### **Opsi A: PWA (Progressive Web App) - MUDAH**

**Konsep:** Web app yang bisa diinstall seperti aplikasi native

**Step 1: Tambahkan file manifest**

Buat file `manifest.json`:
```json
{
  "name": "Black Metal Player",
  "short_name": "BlackMetal",
  "description": "Search and play 7,200+ Black Metal tracks",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#0a0a0a",
  "theme_color": "#DC143C",
  "icons": [
    {
      "src": "/res/icon/trvekvlt_icon.png",
      "sizes": "192x192",
      "type": "image/png"
    }
  ]
}
```

**Step 2: Update HTML**

Tambahkan di `<head>`:
```html
<link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#DC143C">
```

**Step 3: Install di Android**

1. Buka di Chrome
2. Chrome akan prompt: **"Install App"**
3. Tap **Install**

**Hasil:**
- ✅ Icon di home screen
- ✅ Splash screen
- ✅ Full screen (no browser UI)
- ✅ Bisa offline (jika ditambahkan service worker)

---

### **Opsi B: App Android Native (React Native/Flutter) - COMPLEX**

**Konsep:** Bikin app .apk sungguhan yang connect ke API

**Tech Stack:**
- React Native atau Flutter
- Connect ke API server via HTTP
- WebView untuk play YouTube

**Basic Architecture:**

```
┌─────────────────────┐
│   Android App       │
│   (React Native)    │
│                     │
│   - Search screen   │
│   - Results list    │
│   - YouTube player  │
│   - Playlist mgmt   │
└──────────┬──────────┘
           │ HTTP
           ↓
┌─────────────────────┐
│   API Server        │
│   (Flask)           │
│                     │
│   - /search         │
│   - /mix            │
│   - /info           │
└─────────────────────┘
```

**Estimasi Waktu:** 2-5 hari development

---

## 🎯 **REKOMENDASI SAYA:**

### **Untuk Pemula: CARA 1 (Web Browser)**

**Kenapa:**
- ✅ Paling mudah setup
- ✅ Tidak perlu install apapun di Android
- ✅ Interface sudah mobile-friendly
- ✅ Bisa "Add to Home Screen"

**Cara Setup:**
```bash
# 1. Di komputer
cd black-metal-player
source venv/bin/activate
python api_server.py --host 0.0.0.0 --port 5000

# 2. Cari IP
hostname -I
# Output: 192.168.1.100

# 3. Di Android, buka:
http://192.168.1.100:5000
```

**Waktu Setup:** 2 menit!

---

### **Untuk Akses dari Mana Saja: CARA 2B (Ngrok)**

**Kenapa:**
- ✅ Gratis
- ✅ Tidak perlu server online
- ✅ Bisa dari WiFi manapun
- ✅ Setup 5 menit

**Cara Setup:**
```bash
# Terminal 1 - API Server
python api_server.py --host 127.0.0.1 --port 5000

# Terminal 2 - Ngrok
ngrok http 5000

# Output: https://abc123.ngrok.app
# Buka di Android!
```

---

## 📋 **Troubleshooting**

### **Problem: "Cannot connect to server"**

**Solusi:**
```bash
# 1. Cek apakah server jalan
curl http://localhost:5000/health

# 2. Cek firewall
sudo ufw status
sudo ufw allow 5000/tcp

# 3. Cek IP benar
hostname -I

# 4. Pastikan satu WiFi
# Cek di Android: Settings → WiFi → Lihat IP
# Cek di Komputer: hostname -I
# Harus satu subnet (192.168.1.x)
```

---

### **Problem: "Tampilan jelek di Android"**

**Solusi:**
- Pastikan pakai `web_frontend.html` (sudah saya buat mobile-friendly)
- Clear browser cache
- Coba browser lain (Chrome recommended)

---

### **Problem: "Video tidak bisa diputar"**

**Solusi:**
- Tap track → Harus buka YouTube app/browser
- Pastikan ada internet connection
- YouTube tidak diblokir di network

---

## 🚀 **Quick Reference**

### **Command Cheat Sheet:**

```bash
# Jalankan API server
cd black-metal-player && source venv/bin/activate
python api_server.py --host 0.0.0.0 --port 5000

# Cari IP
hostname -I

# Akses dari Android
http://[IP-KOMPUTER]:5000

# Test dari browser
http://localhost:5000/health

# Search via URL
http://[IP]:5000/search?query=burzum

# Generate mix via URL
http://[IP]:5000/mix?count=50
```

---

## 📱 **Screenshot yang Diharapkan:**

```
┌─────────────────────────┐
│  🎸 BLACK METAL         │
│  7,200+ Tracks          │
├─────────────────────────┤
│  [Search: burzum  ]     │
│  [  🔍 Search  ]        │
├─────────────────────────┤
│  [🔀 Generate Mix]      │
├─────────────────────────┤
│  Burzum - Dunkelheit    │
│  youtube.com/watch...   │
│  [Score: 45]            │
├─────────────────────────┤
│  Burzum - Sverddans     │
│  youtube.com/watch...   │
│  [Score: 45]            │
├─────────────────────────┤
│  Burzum - Filosofem     │
│  youtube.com/watch...   │
│  [Score: 45]            │
├─────────────────────────┤
│                         │
│  📊 Database Info       │
│  7,207 tracks           │
│  500+ artists           │
└─────────────────────────┘
```

---

## ✅ **Checklist Setup Android:**

```
□ API server jalan di komputer
□ IP komputer sudah dicatat
□ Android terhubung WiFi yang sama
□ Browser dibuka di Android
□ URL: http://[IP]:5000 sudah diketik
□ Interface web sudah muncul
□ Search sudah dicoba
□ Tap track → YouTube terbuka
□ "Add to Home Screen" sudah dilakukan (opsional)
```

---

## 🤘 **Enjoy!**

Sekarang Anda bisa:
- ✅ Search Black Metal dari Android
- ✅ Generate mix random
- ✅ Play lagu via YouTube
- ✅ Interface cantik & mobile-friendly
- ✅ Seperti aplikasi native!

**Tinggal jalankan:**
```bash
python api_server.py --host 0.0.0.0 --port 5000
```

**Lalu buka di Android:** `http://[IP-KOMPUTER]:5000`

**Done!** 🎸🔥
