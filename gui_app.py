#!/usr/bin/env python3
"""
Black Metal Music Catalog - GUI Application
A PyQt6-based GUI for browsing and playing Black Metal music
"""

import sys
import os
import json
import threading
from pathlib import Path

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QListWidget, QListWidgetItem, QTextEdit, 
                             QSplitter, QGroupBox, QProgressBar, QSlider,
                             QFrame, QScrollArea, QGridLayout, QComboBox)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize, QTimer
from PyQt6.QtGui import QFont, QIcon, QPixmap, QPalette, QColor, QTextCursor


# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))


class BlackMetalTheme:
    """Black Metal color theme"""
    BG_PRIMARY = QColor("#0a0a0a")
    BG_SECONDARY = QColor("#1a1a1a")
    BG_TERTIARY = QColor("#2a2a2a")
    ACCENT_RED = QColor("#8B0000")
    ACCENT_BLOOD = QColor("#DC143C")
    ACCENT_FIRE = QColor("#FF4500")
    TEXT_PRIMARY = QColor("#E0E0E0")
    TEXT_SECONDARY = QColor("#A0A0A0")
    TEXT_GOLD = QColor("#FFD700")
    BORDER_DARK = QColor("#333333")
    SUCCESS = QColor("#228B22")
    
    STYLESHEET = """
    QMainWindow {
        background-color: #0a0a0a;
    }
    
    QWidget {
        background-color: #0a0a0a;
        color: #E0E0E0;
        font-family: 'Segoe UI', 'Arial', sans-serif;
    }
    
    QLabel {
        color: #E0E0E0;
        background-color: transparent;
    }
    
    QLabel#title {
        color: #DC143C;
        font-size: 28px;
        font-weight: bold;
        font-family: 'Georgia', serif;
    }
    
    QLabel#subtitle {
        color: #A0A0A0;
        font-size: 14px;
    }
    
    QLabel#section {
        color: #FFD700;
        font-size: 16px;
        font-weight: bold;
    }
    
    QLineEdit {
        background-color: #1a1a1a;
        color: #E0E0E0;
        border: 2px solid #333333;
        border-radius: 8px;
        padding: 10px 15px;
        font-size: 14px;
    }
    
    QLineEdit:focus {
        border: 2px solid #DC143C;
        background-color: #2a2a2a;
    }
    
    QPushButton {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #8B0000, stop:1 #5c0000);
        color: #E0E0E0;
        border: 2px solid #DC143C;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 14px;
        font-weight: bold;
    }
    
    QPushButton:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #DC143C, stop:1 #8B0000);
    }
    
    QPushButton:pressed {
        background-color: #5c0000;
    }
    
    QPushButton#playBtn {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #228B22, stop:1 #1a5c1a);
        border: 2px solid #32CD32;
    }
    
    QPushButton#playBtn:hover {
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #32CD32, stop:1 #228B22);
    }
    
    QListWidget {
        background-color: #1a1a1a;
        color: #E0E0E0;
        border: 2px solid #333333;
        border-radius: 8px;
        padding: 5px;
        font-size: 13px;
    }
    
    QListWidget::item {
        padding: 8px;
        border-radius: 4px;
        margin: 2px 0;
    }
    
    QListWidget::item:selected {
        background-color: #8B0000;
        color: #FFD700;
    }
    
    QListWidget::item:hover {
        background-color: #2a2a2a;
    }
    
    QTextEdit {
        background-color: #1a1a1a;
        color: #E0E0E0;
        border: 2px solid #333333;
        border-radius: 8px;
        padding: 10px;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 12px;
    }
    
    QGroupBox {
        background-color: #1a1a1a;
        border: 2px solid #333333;
        border-radius: 8px;
        margin-top: 10px;
        padding-top: 10px;
        font-weight: bold;
    }
    
    QGroupBox::title {
        color: #FFD700;
        subcontrol-origin: margin;
        left: 10px;
        padding: 0 5px;
    }
    
    QProgressBar {
        background-color: #1a1a1a;
        border: 2px solid #333333;
        border-radius: 8px;
        text-align: center;
        color: #FFD700;
    }
    
    QProgressBar::chunk {
        background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                          stop:0 #8B0000, stop:1 #DC143C);
        border-radius: 6px;
    }
    
    QSlider::groove:horizontal {
        background: #1a1a1a;
        border: 2px solid #333333;
        height: 8px;
        border-radius: 4px;
    }
    
    QSlider::handle:horizontal {
        background: #DC143C;
        border: 2px solid #FFD700;
        width: 18px;
        margin: -5px 0;
        border-radius: 9px;
    }
    
    QSlider::handle:horizontal:hover {
        background: #FF4500;
    }
    
    QComboBox {
        background-color: #1a1a1a;
        color: #E0E0E0;
        border: 2px solid #333333;
        border-radius: 8px;
        padding: 8px;
        font-size: 13px;
    }
    
    QComboBox::drop-down {
        border: none;
    }
    
    QComboBox QAbstractItemView {
        background-color: #1a1a1a;
        color: #E0E0E0;
        selection-background-color: #8B0000;
    }
    
    QScrollArea {
        background-color: #1a1a1a;
        border: 2px solid #333333;
        border-radius: 8px;
    }
    
    QFrame#separator {
        background-color: #333333;
        max-height: 2px;
    }
    """


class SearchWorker(QThread):
    """Worker thread for searching the database"""
    results_ready = pyqtSignal(list)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, query, search_type="artist"):
        super().__init__()
        self.query = query
        self.search_type = search_type
    
    def run(self):
        try:
            from ovos_utils.fakebus import FakeBus
            from ovos_utils.ocp import MediaType
            from __init__ import BlackMetalSkill
            
            skill = BlackMetalSkill(bus=FakeBus(), skill_id="gui-skill")
            results = list(skill.search_db(self.query, MediaType.MUSIC))
            self.results_ready.emit(results)
        except Exception as e:
            self.error_occurred.emit(str(e))


class PlaylistWorker(QThread):
    """Worker thread for generating playlists"""
    playlist_ready = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, num_entries=50):
        super().__init__()
        self.num_entries = num_entries
    
    def run(self):
        try:
            from ovos_utils.fakebus import FakeBus
            from ovos_utils.ocp import MediaType
            from __init__ import BlackMetalSkill
            
            skill = BlackMetalSkill(bus=FakeBus(), skill_id="gui-skill")
            playlist = skill.get_playlist(num_entries=self.num_entries)
            self.playlist_ready.emit(playlist)
        except Exception as e:
            self.error_occurred.emit(str(e))


class TrackListWidget(QListWidget):
    """Custom list widget for displaying tracks"""
    
    def __init__(self):
        super().__init__()
        self.setIconSize(QSize(64, 64))
        self.setSpacing(5)
        
    def add_track(self, track, index):
        """Add a track item to the list"""
        title = track.get('title', 'Unknown')
        uri = track.get('uri', '')
        thumbnail = track.get('image', '')
        score = track.get('match_confidence', 0)
        
        item = QListWidgetItem()
        
        # Create custom widget for item
        item_widget = QWidget()
        layout = QHBoxLayout(item_widget)
        layout.setSpacing(10)
        
        # Thumbnail
        thumb_label = QLabel()
        thumb_label.setFixedSize(64, 64)
        thumb_label.setStyleSheet("background-color: #2a2a2a; border-radius: 4px;")
        if thumbnail:
            # Load thumbnail asynchronously
            thumb_label.setText("🎵")
            thumb_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Track info
        info_layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #E0E0E0; font-weight: bold; font-size: 13px;")
        title_label.setWordWrap(True)
        
        uri_label = uri.replace("youtube//", "")[:50] + "..."
        uri_label = QLabel(uri_label)
        uri_label.setStyleSheet("color: #A0A0A0; font-size: 11px;")
        uri_label.setWordWrap(True)
        
        score_label = QLabel(f"Score: {score}")
        score_label.setStyleSheet("color: #FFD700; font-size: 11px;")
        
        info_layout.addWidget(title_label)
        info_layout.addWidget(uri_label)
        info_layout.addWidget(score_label)
        
        layout.addWidget(thumb_label)
        layout.addLayout(info_layout)
        
        item.setSizeHint(item_widget.sizeHint())
        self.addItem(item)
        self.setItemWidget(item, item_widget)
        
        # Store track data
        item.setData(Qt.ItemDataRole.UserRole, track)


class BlackMetalGUI(QMainWindow):
    """Main GUI Window"""
    
    def __init__(self):
        super().__init__()
        self.current_track = None
        self.playlist = []
        self.skill = None
        
        self.setup_ui()
        self.setup_theme()
        self.load_database_info()
        
    def setup_ui(self):
        """Setup the UI layout"""
        self.setWindowTitle("🎸 Black Metal Music Catalog - Trve Kvlt")
        self.setGeometry(100, 100, 1400, 900)
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Main layout
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Header
        header_layout = self.create_header()
        main_layout.addLayout(header_layout)
        
        # Separator
        separator1 = QFrame()
        separator1.setObjectName("separator")
        main_layout.addWidget(separator1)
        
        # Search section
        search_section = self.create_search_section()
        main_layout.addWidget(search_section)
        
        # Content splitter
        content_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left panel - Search results
        left_panel = self.create_results_panel()
        content_splitter.addWidget(left_panel)
        
        # Right panel - Details and player
        right_panel = self.create_details_panel()
        content_splitter.addWidget(right_panel)
        
        content_splitter.setSizes([700, 700])
        main_layout.addWidget(content_splitter, 1)
        
        # Player controls at bottom
        player_section = self.create_player_section()
        main_layout.addWidget(player_section)
        
    def create_header(self):
        """Create header section"""
        layout = QHBoxLayout()
        
        # Title
        title_label = QLabel("🎸 BLACK METAL CATALOG")
        title_label.setObjectName("title")
        
        # Subtitle
        subtitle_label = QLabel("Trve Kvlt Since 2026 | 7,200+ Tracks")
        subtitle_label.setObjectName("subtitle")
        
        # Database info button
        info_btn = QPushButton("📊 Database Info")
        info_btn.clicked.connect(self.show_database_info)
        info_btn.setFixedHeight(40)
        
        # Mix button
        mix_btn = QPushButton("🔀 Generate Mix")
        mix_btn.setObjectName("playBtn")
        mix_btn.clicked.connect(self.generate_mix)
        mix_btn.setFixedHeight(40)
        
        layout.addWidget(title_label)
        layout.addSpacing(20)
        layout.addWidget(subtitle_label)
        layout.addStretch()
        layout.addWidget(info_btn)
        layout.addWidget(mix_btn)
        
        return layout
    
    def create_search_section(self):
        """Create search input section"""
        group = QGroupBox("🔍 Search")
        layout = QHBoxLayout(group)
        layout.setSpacing(10)
        
        # Search type selector
        self.search_type_combo = QComboBox()
        self.search_type_combo.addItems(["Artist", "Album", "Song", "Any"])
        self.search_type_combo.setFixedWidth(120)
        self.search_type_combo.setFixedHeight(45)
        
        # Search input
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter band name (e.g., Burzum, Mayhem, Darkthrone, Xasthur)...")
        self.search_input.setFixedHeight(45)
        self.search_input.returnPressed.connect(self.search_tracks)
        
        # Search button
        search_btn = QPushButton("🔍 Search")
        search_btn.setFixedHeight(45)
        search_btn.setFixedWidth(120)
        search_btn.clicked.connect(self.search_tracks)
        
        # Clear button
        clear_btn = QPushButton("✖ Clear")
        clear_btn.setFixedHeight(45)
        clear_btn.setFixedWidth(100)
        clear_btn.clicked.connect(self.clear_results)
        
        layout.addWidget(self.search_type_combo)
        layout.addWidget(self.search_input)
        layout.addWidget(search_btn)
        layout.addWidget(clear_btn)
        
        return group
    
    def create_results_panel(self):
        """Create search results panel"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(5)
        
        # Header
        header = QLabel("📀 Search Results")
        header.setObjectName("section")
        layout.addWidget(header)
        
        # Results count
        self.results_count_label = QLabel("0 tracks found")
        self.results_count_label.setStyleSheet("color: #A0A0A0; font-size: 12px;")
        layout.addWidget(self.results_count_label)
        
        # Track list
        self.track_list = TrackListWidget()
        self.track_list.itemDoubleClicked.connect(self.play_track)
        self.track_list.itemClicked.connect(self.select_track)
        layout.addWidget(self.track_list)
        
        return panel
    
    def create_details_panel(self):
        """Create track details panel"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(5)
        
        # Header
        header = QLabel("ℹ️ Track Details")
        header.setObjectName("section")
        layout.addWidget(header)
        
        # Details text
        self.details_text = QTextEdit()
        self.details_text.setReadOnly(True)
        self.details_text.setPlaceholderText("Select a track to see details...")
        layout.addWidget(self.details_text)
        
        # Log section
        log_header = QLabel("📋 Activity Log")
        log_header.setObjectName("section")
        layout.addWidget(log_header)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMaximumHeight(150)
        self.log_text.setPlaceholderText("Activity log will appear here...")
        layout.addWidget(self.log_text)
        
        return panel
    
    def create_player_section(self):
        """Create player controls section"""
        group = QGroupBox("🎵 Player")
        layout = QVBoxLayout(group)
        
        # Current track info
        self.current_track_label = QLabel("No track selected")
        self.current_track_label.setObjectName("section")
        self.current_track_label.setStyleSheet("font-size: 14px;")
        layout.addWidget(self.current_track_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Time labels
        time_layout = QHBoxLayout()
        self.current_time_label = QLabel("0:00")
        self.current_time_label.setStyleSheet("color: #A0A0A0;")
        self.total_time_label = QLabel("0:00")
        self.total_time_label.setStyleSheet("color: #A0A0A0;")
        time_layout.addWidget(self.current_time_label)
        time_layout.addStretch()
        time_layout.addWidget(self.total_time_label)
        layout.addLayout(time_layout)
        
        # Player controls
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        
        prev_btn = QPushButton("⏮ Previous")
        prev_btn.setFixedHeight(45)
        prev_btn.clicked.connect(self.play_previous)
        
        play_btn = QPushButton("▶ Play")
        play_btn.setObjectName("playBtn")
        play_btn.setFixedHeight(45)
        play_btn.clicked.connect(self.play_current)
        
        next_btn = QPushButton("⏭ Next")
        next_btn.setFixedHeight(45)
        next_btn.clicked.connect(self.play_next)
        
        # Volume slider
        volume_label = QLabel("🔊")
        volume_label.setStyleSheet("color: #A0A0A0;")
        
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(80)
        self.volume_slider.setFixedWidth(150)
        
        open_url_btn = QPushButton("🌐 Open in Browser")
        open_url_btn.setFixedHeight(45)
        open_url_btn.clicked.connect(self.open_in_browser)
        
        controls_layout.addWidget(prev_btn)
        controls_layout.addWidget(play_btn)
        controls_layout.addWidget(next_btn)
        controls_layout.addSpacing(20)
        controls_layout.addWidget(volume_label)
        controls_layout.addWidget(self.volume_slider)
        controls_layout.addStretch()
        controls_layout.addWidget(open_url_btn)
        
        layout.addLayout(controls_layout)
        
        return group
    
    def setup_theme(self):
        """Apply Black Metal theme"""
        self.setStyleSheet(BlackMetalTheme.STYLESHEET)
    
    def log_message(self, message):
        """Add message to log"""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.append(f"[{timestamp}] {message}")
        self.log_text.moveCursor(QTextCursor.MoveOperation.End)
    
    def load_database_info(self):
        """Load and display database info"""
        try:
            bootstrap_path = os.path.join(os.path.dirname(__file__), "bootstrap.json")
            if os.path.exists(bootstrap_path):
                with open(bootstrap_path) as f:
                    data = json.load(f)
                self.log_message(f"Database loaded: {len(data)} tracks")
        except Exception as e:
            self.log_message(f"Error loading database: {e}")
    
    def search_tracks(self):
        """Search for tracks"""
        query = self.search_input.text().strip()
        if not query:
            self.log_message("⚠️ Please enter a search query")
            return
        
        search_type = self.search_type_combo.currentText()
        self.log_message(f"🔍 Searching for: {query} ({search_type})")
        
        # Clear previous results
        self.track_list.clear()
        self.results_count_label.setText("Searching...")
        
        # Start search worker
        self.search_worker = SearchWorker(query, search_type)
        self.search_worker.results_ready.connect(self.display_results)
        self.search_worker.error_occurred.connect(self.search_error)
        self.search_worker.start()
    
    def display_results(self, results):
        """Display search results"""
        self.track_list.clear()
        
        if not results:
            self.results_count_label.setText("No tracks found")
            self.log_message("❌ No results found")
            return
        
        self.results_count_label.setText(f"{len(results)} tracks found")
        self.log_message(f"✅ Found {len(results)} tracks")
        
        for i, track in enumerate(results, 1):
            self.track_list.add_track(track, i)
    
    def search_error(self, error_msg):
        """Handle search error"""
        self.results_count_label.setText("Error occurred")
        self.log_message(f"❌ Search error: {error_msg}")
    
    def select_track(self, item):
        """Handle track selection"""
        track = item.data(Qt.ItemDataRole.UserRole)
        if track:
            self.current_track = track
            self.display_track_details(track)
    
    def play_track(self, item):
        """Handle track double-click to play"""
        track = item.data(Qt.ItemDataRole.UserRole)
        if track:
            self.current_track = track
            self.display_track_details(track)
            self.play_current()
    
    def display_track_details(self, track):
        """Display track details"""
        title = track.get('title', 'Unknown')
        uri = track.get('uri', 'N/A')
        score = track.get('match_confidence', 0)
        image = track.get('image', 'N/A')
        bg_image = track.get('bg_image', 'N/A')
        playback = track.get('playback', 'N/A')
        media_type = track.get('media_type', 'N/A')
        
        details = f"""
<b style="color: #FFD700; font-size: 16px;">{title}</b><br><br>
<b style="color: #A0A0A0;">YouTube URL:</b><br>
<span style="color: #E0E0E0; font-size: 11px;">{uri}</span><br><br>
<b style="color: #A0A0A0;">Match Score:</b> <span style="color: #FFD700;">{score}</span><br><br>
<b style="color: #A0A0A0;">Thumbnail:</b><br>
<span style="color: #E0E0E0; font-size: 11px;">{image}</span><br><br>
<b style="color: #A0A0A0;">Playback:</b> <span style="color: #E0E0E0;">{playback}</span><br>
<b style="color: #A0A0A0;">Media Type:</b> <span style="color: #E0E0E0;">{media_type}</span><br>
"""
        self.details_text.setHtml(details)
    
    def play_current(self):
        """Play current track"""
        if self.current_track:
            title = self.current_track.get('title', 'Unknown')
            uri = self.current_track.get('uri', '')
            self.current_track_label.setText(f"▶ Playing: {title}")
            self.log_message(f"🎵 Playing: {title}")
            self.progress_bar.setValue(50)
            self.current_time_label.setText("0:00")
            self.total_time_label.setText("3:45")
    
    def play_next(self):
        """Play next track"""
        self.log_message("⏭ Next track")
    
    def play_previous(self):
        """Play previous track"""
        self.log_message("⏮ Previous track")
    
    def open_in_browser(self):
        """Open track URL in browser"""
        if self.current_track:
            uri = self.current_track.get('uri', '')
            if uri.startswith("youtube//"):
                url = uri.replace("youtube//", "")
                import subprocess
                subprocess.run(["xdg-open", url])
                self.log_message(f"🌐 Opening in browser: {url}")
    
    def generate_mix(self):
        """Generate random Black Metal mix"""
        self.log_message("🔀 Generating random mix...")
        
        self.mix_worker = PlaylistWorker(num_entries=50)
        self.mix_worker.playlist_ready.connect(self.display_mix)
        self.mix_worker.error_occurred.connect(self.mix_error)
        self.mix_worker.start()
    
    def display_mix(self, playlist):
        """Display generated mix"""
        title = playlist.get('title', 'Black Metal Mix')
        track_count = len(playlist.get('playlist', []))
        
        self.log_message(f"✅ Generated: {title} ({track_count} tracks)")
        self.details_text.setHtml(f"""
<b style="color: #FFD700; font-size: 18px;">{title}</b><br><br>
<b style="color: #A0A0A0;">Total Tracks:</b> <span style="color: #E0E0E0;">{track_count}</span><br><br>
<b style="color: #A0A0A0;">Score:</b> <span style="color: #FFD700;">{playlist.get('match_confidence', 0)}</span><br><br>
<i style="color: #A0A0A0;">Double-click any track in the results to play</i>
""")
        
        # Add mix tracks to results
        self.track_list.clear()
        tracks = playlist.get('playlist', [])
        self.results_count_label.setText(f"{len(tracks)} tracks in mix")
        
        for i, track in enumerate(tracks[:20], 1):  # Show first 20
            self.track_list.add_track(track, i)
        
        if len(tracks) > 20:
            self.log_message(f"... and {len(tracks) - 20} more tracks")
    
    def mix_error(self, error_msg):
        """Handle mix generation error"""
        self.log_message(f"❌ Mix error: {error_msg}")
    
    def clear_results(self):
        """Clear search results"""
        self.track_list.clear()
        self.search_input.clear()
        self.results_count_label.setText("0 tracks found")
        self.details_text.clear()
        self.log_message("🗑 Results cleared")
    
    def show_database_info(self):
        """Show database information"""
        try:
            bootstrap_path = os.path.join(os.path.dirname(__file__), "bootstrap.json")
            if os.path.exists(bootstrap_path):
                with open(bootstrap_path) as f:
                    data = json.load(f)
                
                # Count unique artists
                artists = set()
                for track_data in data.values():
                    title = track_data.get('title', '')
                    if '-' in title:
                        artist = title.split('-')[0].strip()
                        artists.add(artist)
                
                info = f"""
<b style="color: #FFD700; font-size: 18px;">📊 Database Information</b><br><br>
<b style="color: #A0A0A0;">Total Tracks:</b> <span style="color: #E0E0E0; font-size: 16px;">{len(data):,}</span><br>
<b style="color: #A0A0A0;">Unique Artists:</b> <span style="color: #E0E0E0; font-size: 16px;">{len(artists)}</span><br><br>
<b style="color: #A0A0A0;">Database Size:</b> <span style="color: #E0E0E0;">{os.path.getsize(bootstrap_path) / 1024 / 1024:.2f} MB</span><br><br>
<i style="color: #A0A0A0;">Some popular artists:</i><br>
<span style="color: #E0E0E0;">{', '.join(list(artists)[:20])}...</span>
"""
                self.details_text.setHtml(info)
                self.log_message(f"📊 Database info: {len(data):,} tracks, {len(artists)} artists")
        except Exception as e:
            self.log_message(f"❌ Error showing database info: {e}")


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Black Metal Music Catalog")
    app.setApplicationVersion("0.0.1")
    app.setOrganizationName("Trve Kvlt")
    
    # Create and show main window
    window = BlackMetalGUI()
    window.show()
    
    # Log startup
    window.log_message("🎸 Black Metal Music Catalog GUI started")
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
