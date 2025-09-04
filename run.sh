#!/bin/bash
# Quick start script

echo "Subject Expert GUI Launcher"
echo "==========================="
echo "1. Unified Interface (port 8082)"
echo "2. Flask Web (port 9000)"
echo "3. Setup Ollama + Run"
echo "4. Install only"
read -p "Choose option [1-4]: " choice

# Setup environment
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate
echo "Installing dependencies..."
pip install -r requirements.txt

# Setup Ollama if needed
setup_ollama() {
    # Create pvc directory if it doesn't exist
    mkdir -p pvc
    
    if ! command -v ollama &> /dev/null; then
        echo "Installing Ollama..."
        curl -fsSL https://ollama.ai/install.sh | sh
    fi
    
    echo "Setting Ollama model storage to local pvc folder..."
    export OLLAMA_MODELS="$(pwd)/pvc"
    
    echo "Starting Ollama service..."
    ollama serve &
    sleep 3
    
    echo "Pulling small model (llama3.2:1b) to pvc..."
    ollama pull llama3.2:1b
}

# Run selected option
case $choice in
    1) streamlit run unified_gui.py --server.port 8082 ;;
    2) python simple_web.py ;;
    3) setup_ollama && streamlit run unified_gui.py --server.port 8082 ;;
    4) echo "Setup complete!" ;;
    *) echo "Invalid option. Running unified interface..."
       streamlit run unified_gui.py --server.port 8082 ;;
esac