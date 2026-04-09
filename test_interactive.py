#!/usr/bin/env python3
"""
Black Metal Music Catalog - Interactive Test
Test script untuk mencari dan menampilkan Black Metal music
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType
from __init__ import BlackMetalSkill


def print_separator():
    print("\n" + "=" * 80 + "\n")


def print_track(track, index=None):
    prefix = f"{index}. " if index else ""
    title = track.get('title', 'Unknown')
    print(f"{prefix}{title}")
    
    if 'uri' in track:
        print(f"   URL: {track['uri']}")
    elif 'playlist' in track:
        print(f"   Playlist with {len(track['playlist'])} tracks")
    
    if 'match_confidence' in track:
        print(f"   Score: {track['match_confidence']}")
    if track.get('image'):
        print(f"   Thumbnail: {track['image']}")
    print()


def main():
    print("=" * 80)
    print("  BLACK METAL MUSIC CATALOG - Interactive Test")
    print("=" * 80)
    print()
    
    # Initialize skill
    print("🔄 Initializing Black Metal Skill...")
    try:
        skill = BlackMetalSkill(bus=FakeBus(), skill_id="skill-trve-kvlt.test")
        print("✓ Skill initialized successfully")
    except Exception as e:
        print(f"❌ Error initializing skill: {e}")
        return 1
    
    print_separator()
    
    # Interactive search
    while True:
        print("🔍  Search Commands:")
        print("  - Enter artist name (e.g., 'burzum', 'xasthur', 'mayhem')")
        print("  - Enter album name")
        print("  - Enter song name")
        print("  - Type 'black metal' for random mix")
        print("  - Type 'quit' or 'exit' to stop")
        print()
        
        query = input("Enter search query: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye! Stay Trve! 🤘")
            break
        
        if not query:
            continue
        
        print(f"\n🔍 Searching for: {query}")
        print("-" * 80)
        
        # Search for music
        results = list(skill.search_db(query, MediaType.MUSIC))
        
        if not results:
            print("❌ No results found. Try a different query.")
            print_separator()
            continue
        
        print(f"\n✓ Found {len(results)} result(s)!\n")
        
        # Display results
        for i, track in enumerate(results[:10], 1):  # Show max 10 results
            print_track(track, i)
        
        if len(results) > 10:
            print(f"... and {len(results) - 10} more results")
        
        print_separator()
    
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n🛑 Interrupted by user")
        sys.exit(0)
