#!/bin/bash

# 🎸 Black Metal Music Catalog - Quick Launcher
# Penggunaan: ./black-metal.sh [COMMAND]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_header() {
    echo -e "${BLUE}"
    echo "================================================"
    echo "  🎸  Black Metal Music Catalog"
    echo "  Trve Kvlt since 2026"
    echo "================================================"
    echo -e "${NC}"
}

check_venv() {
    if [ ! -d "venv" ]; then
        echo -e "${RED}❌ Virtual environment tidak ditemukan!${NC}"
        echo "Jalankan: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
        exit 1
    fi
}

case "${1:-test}" in
    test|t)
        print_header
        check_venv
        source venv/bin/activate
        echo -e "${GREEN}✓${NC} Memulai Interactive Test..."
        echo ""
        python test_interactive.py
        ;;
    
    gui|g)
        print_header
        check_venv
        source venv/bin/activate
        echo -e "${GREEN}✓${NC} Memulai Black Metal GUI..."
        echo ""
        python gui_app.py
        ;;
    
    run|r|full)
        print_header
        check_venv
        echo -e "${GREEN}✓${NC} Memulai Full OVOS Services..."
        echo ""
        ./run_ovos.sh
        ;;
    
    search|s)
        print_header
        check_venv
        source venv/bin/activate
        QUERY="$2"
        if [ -z "$QUERY" ]; then
            echo -e "${YELLOW}⚠️  Usage: $0 search <query>${NC}"
            echo "Example: $0 search burzum"
            exit 1
        fi
        echo -e "${GREEN}✓${NC} Searching for: ${YELLOW}$QUERY${NC}"
        echo ""
        python -c "
import sys, os
sys.path.insert(0, '.')
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType
from __init__ import BlackMetalSkill

skill = BlackMetalSkill(bus=FakeBus(), skill_id='quick-search')
results = list(skill.search_db('$QUERY', MediaType.MUSIC))

if not results:
    print('❌ No results found')
    sys.exit(1)

print(f'✓ Found {len(results)} result(s):\n')
for i, track in enumerate(results[:10], 1):
    title = track.get('title', 'Unknown')
    uri = track.get('uri', 'N/A')
    print(f'{i}. {title}')
    print(f'   {uri}')
    print()

if len(results) > 10:
    print(f'... and {len(results) - 10} more')
"
        ;;
    
    info|i)
        print_header
        echo "📊 Database Info:"
        echo ""
        if [ -f "bootstrap.json" ]; then
            ENTRIES=$(python -c "import json; data=json.load(open('bootstrap.json')); print(len(data))")
            echo "   Total tracks: $ENTRIES"
        fi
        echo ""
        echo "📁 Files:"
        ls -lh *.py *.json *.md *.sh 2>/dev/null | awk '{print "   " $NF " (" $5 ")"}'
        echo ""
        ;;
    
    help|h|*)
        print_header
        echo "Usage: $0 [COMMAND] [ARGS]"
        echo ""
        echo "Commands:"
        echo "  test, t          Interactive test mode"
        echo "  gui, g           Launch GUI application 🎨"
        echo "  run, r, full     Full OVOS services"
        echo "  search, s <q>    Quick search for <query>"
        echo "  info, i          Show database info"
        echo "  help, h          Show this help"
        echo ""
        echo "Examples:"
        echo "  $0                    # Interactive mode"
        echo "  $0 gui                # Launch GUI"
        echo "  $0 search burzum      # Search Burzum tracks"
        echo "  $0 info               # Show database stats"
        ;;
esac
