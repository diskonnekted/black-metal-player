# 🎸 Black Metal Music Catalog & Player

> **Your personal Black Metal music discovery platform** - Browse, search, and play 7,200+ Black Metal tracks from YouTube

![Black Metal](./res/bg.png)

---

## 🎯 What is This?

A **Black Metal music catalog and player** application built as an OpenVoiceOS (OVOS) skill plugin. It provides:

- 📚 **7,200+ curated Black Metal tracks** from YouTube
- 🔍 **Easy search** by artist, album, or song name
- 🔀 **Random mix generator** - like your personal Black Metal radio
- 🎨 **Beautiful GUI** with dark Black Metal theme
- 🌐 **REST API** for server deployments
- 🔌 **OVOS integration** - voice control ready

---

## ✨ Features

### 🎵 Music Discovery
- **Search** across 7,200+ Black Metal tracks
- **Browse** by artist, album, or song
- **Generate random mixes** (50 tracks per mix)
- **View track details** with YouTube URLs & thumbnails

### 🖥️ Multiple Interfaces
1. **GUI Application** (PyQt6) - Beautiful desktop interface
2. **Command Line** - Quick terminal searches
3. **REST API** - Server deployment ready
4. **OVOS Skill** - Voice control integration

### 🎨 GUI Features
- Dark Black Metal themed UI (black & blood red)
- Real-time search results
- Track details panel with thumbnails
- Player controls (play, next, previous)
- Volume slider
- Activity log
- Database statistics
- One-click open in browser

---

## 📦 Installation

### **Quick Install (Desktop)**

```bash
# Clone the repository
git clone https://github.com/diskonnekted/black-metal-player.git
cd black-metal-player

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
pip install PyQt6 yt-dlp ahocorasick_ner

# Install the skill
pip install -e .
```

### **Server Install (Ubuntu/Debian)**

```bash
# Update system
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip python3-venv git

# Clone and setup
git clone https://github.com/diskonnekted/black-metal-player.git
cd black-metal-player
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install ahocorasick_ner yt-dlp

# Install skill
pip install -e .
```

---

## 🚀 Usage

### **1. GUI Application (Recommended for Desktop)**

```bash
# Launch GUI
python gui_app.py

# Or use the launcher script
./black-metal.sh gui
```

**GUI Features:**
- 🔍 Search for bands/artists
- 📀 View search results with thumbnails
- ℹ️ See detailed track information
- 🔀 Generate random Black Metal mixes
- 🎵 Player controls
- 🌐 Open tracks in browser (YouTube)
- 📊 View database statistics

### **2. Command Line Search**

```bash
# Quick search
./black-metal.sh search burzum

# Interactive mode
./black-metal.sh test

# Database info
./black-metal.sh info
```

**Example Output:**
```
🔍 Searching for: burzum

✓ Found 12 result(s):

1. Burzum - Dunkelheit
   youtube//https://youtube.com/watch?v=DPyOhP1GTRQ

2. Burzum - Sverddans
   youtube//https://youtube.com/watch?v=cXd2SxuyMTE

3. Burzum - Filosofem (Full Album)
   youtube//https://youtube.com/watch?v=iMQGOwl3NKc
```

### **3. Python API**

```python
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType
from __init__ import BlackMetalSkill

# Initialize skill
skill = BlackMetalSkill(bus=FakeBus(), skill_id="my-app")

# Search for tracks
results = list(skill.search_db("mayhem", MediaType.MUSIC))

for track in results:
    print(f"{track['title']}")
    print(f"  URL: {track['uri']}")

# Generate random mix
mix = skill.get_playlist(num_entries=50)
print(f"Generated: {mix['title']}")
print(f"Tracks: {len(mix['playlist'])}")
```

### **4. REST API Server**

```bash
# Start API server
python api_server.py --port 5000

# Access from browser/curl
curl "http://localhost:5000/search?query=darkthrone"
curl "http://localhost:5000/mix?count=50"
curl "http://localhost:5000/info"
```

---

## 🎸 Available Commands (GUI)

| Action | How |
|--------|-----|
| Search band | Type name → Click Search |
| Play track | Double-click on track |
| Generate mix | Click "🔀 Generate Mix" button |
| View details | Single-click on track |
| Open in browser | Select track → Click "🌐 Open in Browser" |
| Database info | Click "📊 Database Info" button |

---

## 📊 Database Information

- **Total Tracks:** 7,200+ Black Metal songs
- **Source:** YouTube (via bootstrap.json)
- **Popular Artists:** Burzum, Mayhem, Darkthrone, Immortal, Xasthur, Emperor, Dimmu Borgir, and hundreds more
- **Auto-sync:** Database updates from GitHub every 1-24 hours

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────┐
│          User Interface Layer                │
│  ┌──────────┬──────────┬──────────┬────────┐ │
│  │   GUI    │   CLI    │   API    │  OVOS  │ │
│  │ (PyQt6)  │(Terminal)│ (Flask)  │(Voice) │ │
│  └──────────┴──────────┴──────────┴────────┘ │
└──────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│         Black Metal Skill Layer              │
│  ┌────────────────────────────────────────┐  │
│  │  BlackMetalSkill (OVOSCommonPlayback)  │  │
│  │  - Search database                     │  │
│  │  - Generate playlists                  │  │
│  │  - Return YouTube URLs                 │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│            Data Layer                        │
│  ┌────────────────────────────────────────┐  │
│  │  bootstrap.json (7,200+ tracks)        │  │
│  │  - Title, URL, Thumbnail, Duration     │  │
│  │  - Auto-synced from GitHub             │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│          Playback Layer                      │
│  ┌────────────────────────────────────────┐  │
│  │  YouTube (via yt-dlp)                  │  │
│  │  - Extract stream URLs                 │  │
│  │  - Audio/Video playback                │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
black-metal-player/
├── __init__.py              # Main skill code (OVOSCommonPlaybackSkill)
├── gui_app.py               # PyQt6 GUI application
├── api_server.py            # REST API server (Flask)
├── test_interactive.py      # Interactive CLI test script
├── black-metal.sh           # Main launcher script
├── bootstrap.json           # Database: 7,200+ tracks
├── requirements.txt         # Python dependencies
├── setup.py                 # Package configuration
├── README.md                # This file
├── .gitignore              # Git ignore rules
├── res/                    # Resources (images, icons)
│   ├── bg.png              # Background image
│   └── icon/               # Application icons
└── ui/                     # UI resources
    ├── bg.png              # GUI background
    └── trvekvlt_icon.png   # Application icon
```

---

## 🔧 Configuration

### OVOS Integration

To use this as an OVOS skill (voice control):

```bash
# 1. Install OVOS
sudo sh -c "$(curl -fsSL https://raw.githubusercontent.com/OpenVoiceOS/ovos-installer/main/installer.sh)"

# 2. Install this skill
cd black-metal-player
pip install -e .

# 3. Voice commands
"Hey Mycroft, play black metal"
"Hey Mycroft, play Burzum"
"Hey Mycroft, open black metal menu"
```

### API Server Configuration

```bash
# Custom port
python api_server.py --port 8080

# Bind to specific interface
python api_server.py --host 0.0.0.0 --port 5000
```

---

## 🎯 Use Cases

### **Desktop User**
- Launch GUI → Search bands → Play music
- Generate random mixes for background listening
- Explore new Black Metal artists

### **Server Deployment**
- Run as API backend for web/mobile apps
- Provide Black Metal recommendations service
- Integrate with existing music players

### **OVOS User**
- Voice-controlled Black Metal playback
- Hands-free music discovery
- Smart home integration

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the **Apache-2.0 License** - see the [LICENSE](LICENSE) file for details.

---

## 👤 Credits

- **Original Author:** JarbasAi
- **GUI Development:** diskonnekted
- **Category:** Entertainment / Music
- **Tags:** #music #black-metal #video #entertainment

---

## 🤘 Support

As a Black Metal fan project, this is made with ❤️ for the community.

**Stay Trve, Stay Kvlt!** 🎸🔥

---

## 📞 Contact

- **Repository:** https://github.com/diskonnekted/black-metal-player
- **Issues:** https://github.com/diskonnekted/black-metal-player/issues
- **Original:** https://github.com/JarbasSkills/skill-trve-kvlt
