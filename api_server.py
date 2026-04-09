#!/usr/bin/env python3
"""
Black Metal Music Catalog - REST API Server
Flask-based REST API for Black Metal music search and playlist generation
"""

import sys
import os
import json
import argparse
from datetime import datetime
from functools import wraps

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, jsonify, request, send_from_directory
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType
from __init__ import BlackMetalSkill

# Initialize Flask app
app = Flask(__name__, static_folder='res', static_url_path='/static')

# Global skill instance
skill_instance = None


def get_skill():
    """Get or create skill instance"""
    global skill_instance
    if skill_instance is None:
        skill_instance = BlackMetalSkill(bus=FakeBus(), skill_id="api-server")
    return skill_instance


def format_track(track):
    """Format track data for API response"""
    return {
        "title": track.get("title", "Unknown"),
        "uri": track.get("uri", ""),
        "url": track.get("uri", "").replace("youtube//", ""),
        "thumbnail": track.get("image", ""),
        "match_confidence": track.get("match_confidence", 0),
        "playback": str(track.get("playback", "")),
        "media_type": str(track.get("media_type", ""))
    }


@app.route('/')
def index():
    """API documentation"""
    return jsonify({
        "name": "Black Metal Music Catalog API",
        "version": "0.0.1",
        "description": "Search and browse 7,200+ Black Metal tracks",
        "endpoints": {
            "GET /search?query=<query>&type=<type>": "Search for tracks",
            "GET /mix?count=<count>": "Generate random playlist",
            "GET /info": "Get database information",
            "GET /health": "Health check"
        },
        "examples": {
            "search_artist": "/search?query=burzum&type=artist",
            "search_album": "/search?query=filosofem&type=album",
            "search_song": "/search?query=dunkelheit&type=song",
            "generate_mix": "/mix?count=50"
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "black-metal-api"
    })


@app.route('/search')
def search():
    """Search for tracks"""
    try:
        query = request.args.get('query', '').strip()
        search_type = request.args.get('type', 'any').lower()
        
        if not query:
            return jsonify({
                "error": "Missing 'query' parameter",
                "example": "/search?query=burzum"
            }), 400
        
        skill = get_skill()
        results = list(skill.search_db(query, MediaType.MUSIC))
        
        # Format results
        formatted_results = [format_track(track) for track in results]
        
        return jsonify({
            "query": query,
            "search_type": search_type,
            "count": len(formatted_results),
            "results": formatted_results
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "query": request.args.get('query', '')
        }), 500


@app.route('/mix')
def generate_mix():
    """Generate random Black Metal mix"""
    try:
        count = request.args.get('count', 50, type=int)
        count = min(count, 100)  # Limit to 100 tracks
        
        skill = get_skill()
        playlist = skill.get_playlist(num_entries=count)
        
        # Format playlist tracks
        formatted_tracks = [format_track(track) for track in playlist.get('playlist', [])]
        
        return jsonify({
            "title": playlist.get('title', 'Black Metal Mix'),
            "match_confidence": playlist.get('match_confidence', 0),
            "count": len(formatted_tracks),
            "tracks": formatted_tracks
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


@app.route('/info')
def info():
    """Get database information"""
    try:
        bootstrap_path = os.path.join(os.path.dirname(__file__), "bootstrap.json")
        
        if not os.path.exists(bootstrap_path):
            return jsonify({
                "error": "Database file not found"
            }), 404
        
        with open(bootstrap_path) as f:
            data = json.load(f)
        
        # Extract unique artists
        artists = set()
        for track_data in data.values():
            title = track_data.get('title', '')
            if '-' in title:
                artist = title.split('-')[0].strip()
                artists.add(artist)
        
        # Get file size
        file_size = os.path.getsize(bootstrap_path)
        
        return jsonify({
            "total_tracks": len(data),
            "unique_artists": len(artists),
            "database_size_mb": round(file_size / 1024 / 1024, 2),
            "database_size_bytes": file_size,
            "sample_artists": sorted(list(artists))[:50],
            "bootstrap_file": "bootstrap.json"
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


@app.route('/track/<path:track_id>')
def get_track(track_id):
    """Get specific track by ID (YouTube video ID)"""
    try:
        bootstrap_path = os.path.join(os.path.dirname(__file__), "bootstrap.json")
        
        if not os.path.exists(bootstrap_path):
            return jsonify({
                "error": "Database file not found"
            }), 404
        
        with open(bootstrap_path) as f:
            data = json.load(f)
        
        # Find track
        track_key = f"https://youtube.com/watch?v={track_id}"
        if track_key in data:
            track_data = data[track_key]
            return jsonify({
                "id": track_id,
                "title": track_data.get('title', 'Unknown'),
                "author": track_data.get('author', 'Unknown'),
                "url": track_key,
                "thumbnail": track_data.get('thumbnail', ''),
                "duration": track_data.get('duration', 0),
                "tags": track_data.get('tags', [])
            })
        else:
            return jsonify({
                "error": "Track not found",
                "id": track_id
            }), 404
    
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "error": "Endpoint not found",
        "available_endpoints": [
            "/",
            "/health",
            "/search?query=<query>",
            "/mix?count=<count>",
            "/info"
        ]
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        "error": "Internal server error",
        "message": str(error)
    }), 500


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Black Metal Music Catalog API Server')
    parser.add_argument('--host', default='0.0.0.0', help='Host to bind to (default: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=5000, help='Port to bind to (default: 5000)')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("  🎸 Black Metal Music Catalog API Server")
    print("=" * 60)
    print()
    print(f"  Host: {args.host}")
    print(f"  Port: {args.port}")
    print(f"  Debug: {args.debug}")
    print()
    print("  Endpoints:")
    print("    GET /              - API info")
    print("    GET /health         - Health check")
    print("    GET /search?query=X - Search tracks")
    print("    GET /mix?count=N    - Generate mix")
    print("    GET /info           - Database info")
    print()
    print(f"  Server running at: http://{args.host}:{args.port}")
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    print()
    
    # Run Flask app
    app.run(host=args.host, port=args.port, debug=args.debug)


if __name__ == "__main__":
    main()
