#!/bin/bash

###############################################################################
#
#  Excalidraw GitHub Sync - Installation & Dependency Checker
#
#  This script verifies all dependencies are installed and configured:
#  - OpenCode CLI
#  - Required AI model (Google Gemini 2.5 Flash)
#  - Python libraries (watchdog, gitpython)
#  - Git
#
#  Usage: bash installer.sh
#
###############################################################################

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Emoji
CHECK="✅"
CROSS="❌"
WARNING="⚠️"
INFO="ℹ️"
GEAR="⚙️"

echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                                                                ║"
echo "║   🎨  Excalidraw GitHub Sync - Installer & Checker            ║"
echo "║                                                                ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Track overall status
INSTALL_SUCCESS=true

###############################################################################
# 1. Check Git
###############################################################################
echo -e "${BLUE}${GEAR}  Checking Git...${NC}"

if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version | awk '{print $3}')
    echo -e "${GREEN}${CHECK}  Git is installed: v${GIT_VERSION}${NC}"
else
    echo -e "${RED}${CROSS}  Git is NOT installed${NC}"
    echo -e "${YELLOW}${INFO}  Install with:${NC}"
    echo "    brew install git          # macOS"
    echo "    apt-get install git       # Ubuntu/Debian"
    echo "    yum install git           # CentOS/RHEL"
    INSTALL_SUCCESS=false
fi

###############################################################################
# 2. Check Python & Dependencies
###############################################################################
echo ""
echo -e "${BLUE}${GEAR}  Checking Python dependencies...${NC}"

# Check Python 3
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | awk '{print $2}')
    echo -e "${GREEN}${CHECK}  Python 3 is installed: v${PYTHON_VERSION}${NC}"
else
    echo -e "${RED}${CROSS}  Python 3 is NOT installed${NC}"
    echo -e "${YELLOW}${INFO}  Install with:${NC}"
    echo "    brew install python3      # macOS"
    echo "    apt-get install python3   # Ubuntu/Debian"
    INSTALL_SUCCESS=false
fi

# Check pip3
if command -v pip3 &> /dev/null; then
    echo -e "${GREEN}${CHECK}  pip3 is installed${NC}"
else
    echo -e "${RED}${CROSS}  pip3 is NOT installed${NC}"
    echo -e "${YELLOW}${INFO}  Install with:${NC}"
    echo "    python3 -m ensurepip"
    INSTALL_SUCCESS=false
fi

# Check watchdog
echo -n "    Checking watchdog... "
if python3 -c "import watchdog" 2>/dev/null; then
    WATCHDOG_VERSION=$(python3 -c "import watchdog; print(watchdog.__version__)" 2>/dev/null || echo "unknown")
    echo -e "${GREEN}${CHECK}${NC} v${WATCHDOG_VERSION}"
else
    echo -e "${RED}${CROSS}${NC}"
    echo -e "${YELLOW}${INFO}  Install with: pip3 install watchdog${NC}"
    INSTALL_SUCCESS=false
fi

# Check gitpython
echo -n "    Checking GitPython... "
if python3 -c "import git" 2>/dev/null; then
    GITPYTHON_VERSION=$(python3 -c "import git; print(git.__version__)" 2>/dev/null || echo "unknown")
    echo -e "${GREEN}${CHECK}${NC} v${GITPYTHON_VERSION}"
else
    echo -e "${RED}${CROSS}${NC}"
    echo -e "${YELLOW}${INFO}  Install with: pip3 install gitpython${NC}"
    INSTALL_SUCCESS=false
fi

###############################################################################
# 3. Check OpenCode
###############################################################################
echo ""
echo -e "${BLUE}${GEAR}  Checking OpenCode CLI...${NC}"

if command -v opencode &> /dev/null; then
    OPENCODE_VERSION=$(opencode --version 2>/dev/null || echo "unknown")
    echo -e "${GREEN}${CHECK}  OpenCode is installed: ${OPENCODE_VERSION}${NC}"
else
    echo -e "${RED}${CROSS}  OpenCode CLI is NOT installed${NC}"
    echo -e "${YELLOW}${INFO}  Install with:${NC}"
    echo "    npm install -g opencode"
    echo ""
    echo "    Then set up your API keys:"
    echo "    - Google Gemini: https://aistudio.google.com"
    echo "    - Export: export GOOGLE_API_KEY='your-key'"
    INSTALL_SUCCESS=false
fi

###############################################################################
# 4. Check OpenCode Models
###############################################################################
if command -v opencode &> /dev/null; then
    echo ""
    echo -e "${BLUE}${GEAR}  Checking available AI models...${NC}"
    
    # Try to list models
    MODELS_OUTPUT=$(opencode models list 2>&1 || echo "ERROR")
    
    if [[ "$MODELS_OUTPUT" == "ERROR" ]] || [[ -z "$MODELS_OUTPUT" ]]; then
        echo -e "${YELLOW}${WARNING}  Could not list models${NC}"
        echo -e "${YELLOW}${INFO}  This may mean:${NC}"
        echo "    1. API keys not configured"
        echo "    2. OpenCode not fully initialized"
        echo ""
        echo -e "${YELLOW}${INFO}  To set up Google Gemini:${NC}"
        echo "    1. Get an API key: https://aistudio.google.com"
        echo "    2. Set environment variable:"
        echo "       export GOOGLE_API_KEY='sk-xxxxx'"
        echo "    3. Test: opencode models list | grep gemini"
        INSTALL_SUCCESS=false
    else
        # Check specifically for gemini-2.5-flash
        echo -n "    Checking for google/gemini-2.5-flash... "
        if echo "$MODELS_OUTPUT" | grep -q "gemini-2.5-flash" || echo "$MODELS_OUTPUT" | grep -q "gemini-2"; then
            echo -e "${GREEN}${CHECK}${NC} Available"
        else
            echo -e "${YELLOW}${WARNING}${NC} Not in current list"
            echo ""
            echo -e "${YELLOW}${INFO}  Available models:${NC}"
            echo "$MODELS_OUTPUT" | head -10 | sed 's/^/    /'
            echo ""
            echo -e "${YELLOW}${INFO}  If you have a Google API key, try:${NC}"
            echo "    export GOOGLE_API_KEY='your-key'"
            echo "    opencode models list --refresh"
        fi
        
        # Show what models are available
        echo ""
        echo -e "${BLUE}${INFO}  Your available models:${NC}"
        echo "$MODELS_OUTPUT" | head -15 | sed 's/^/    /'
    fi
fi

###############################################################################
# 5. Check Repository Structure
###############################################################################
echo ""
echo -e "${BLUE}${GEAR}  Checking repository structure...${NC}"

FILES_TO_CHECK=(
    "excalidraw_sync.py"
    "opencode.json"
    "@prompt.md"
    ".opencode/agents/git_conflict_resolver.md"
    ".opencode/skills/git-conflict-resolver/SKILL.md"
)

REPO_OK=true
for file in "${FILES_TO_CHECK[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}${CHECK}  $file${NC}"
    else
        echo -e "${RED}${CROSS}  $file (MISSING)${NC}"
        REPO_OK=false
    fi
done

###############################################################################
# 6. Summary & Next Steps
###############################################################################
echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                        SUMMARY                                 ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

if [ "$INSTALL_SUCCESS" = true ] && [ "$REPO_OK" = true ]; then
    echo -e "${GREEN}${CHECK}  All dependencies are installed!${NC}"
    echo ""
    echo -e "${GREEN}You are ready to use Excalidraw GitHub Sync!${NC}"
    echo ""
    echo -e "${BLUE}${GEAR}  Next steps:${NC}"
    echo ""
    echo "  1. Start the sync:"
    echo "     python3 excalidraw_sync.py"
    echo ""
    echo "  2. Open your .excalidraw file in Excalidraw"
    echo ""
    echo "  3. Make edits - changes will auto-sync to GitHub!"
    echo ""
    echo "  4. View the flowchart for detailed process:"
    echo "     FLOWCHART.excalidraw (open with https://excalidraw.com)"
    echo ""
else
    echo -e "${RED}${CROSS}  Some dependencies are missing!${NC}"
    echo ""
    echo -e "${YELLOW}${WARNING}  Issues found:${NC}"
    
    if [ "$INSTALL_SUCCESS" = false ]; then
        echo "    - Missing development tools or Python libraries"
    fi
    
    if [ "$REPO_OK" = false ]; then
        echo "    - Missing configuration files"
        echo "    - Run: opencode setup"
    fi
    
    echo ""
    echo -e "${BLUE}${GEAR}  To install missing dependencies:${NC}"
    echo ""
    
    if ! command -v python3 &> /dev/null; then
        echo "  Install Python 3:"
        echo "    brew install python3     # macOS"
        echo "    apt-get install python3  # Ubuntu"
        echo ""
    fi
    
    if ! python3 -c "import watchdog" 2>/dev/null; then
        echo "  Install Python libraries:"
        echo "    pip3 install watchdog gitpython"
        echo ""
    fi
    
    if ! command -v opencode &> /dev/null; then
        echo "  Install OpenCode:"
        echo "    npm install -g opencode"
        echo ""
        echo "  Then set up AI model:"
        echo "    1. Get API key: https://aistudio.google.com"
        echo "    2. export GOOGLE_API_KEY='your-key'"
        echo "    3. Test: opencode models list | grep gemini"
        echo ""
    fi
    
    echo -e "${YELLOW}${INFO}  After installing, run this script again:${NC}"
    echo "    bash installer.sh"
    echo ""
fi

###############################################################################
# 7. Optional: Test the sync script
###############################################################################
echo ""
echo -e "${BLUE}${GEAR}  Optional: Test the sync script${NC}"
echo ""
echo "  To verify everything works:"
echo "    python3 excalidraw_sync.py --help"
echo ""
echo "  To run in test mode (single sync only):"
echo "    python3 excalidraw_sync.py -f test_drawing.excalidraw -u test_user"
echo ""

###############################################################################
# 8. Exit with appropriate code
###############################################################################
echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║              Installation Check Complete                      ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

if [ "$INSTALL_SUCCESS" = true ] && [ "$REPO_OK" = true ]; then
    echo -e "${GREEN}✨ Ready to go! Happy drawing and syncing! 🎨${NC}"
    echo ""
    exit 0
else
    echo -e "${YELLOW}${WARNING}  Please install missing dependencies and try again.${NC}"
    echo ""
    exit 1
fi
