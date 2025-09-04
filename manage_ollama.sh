#!/bin/bash
# Ollama model management script

# Set Ollama models path to local pvc folder
export OLLAMA_MODELS="$(pwd)/pvc"

echo "Ollama Model Manager"
echo "==================="
echo "Models stored in: $(pwd)/pvc"
echo ""
echo "1. List available models"
echo "2. Pull new model"
echo "3. Remove model"
echo "4. Start Ollama service"
echo "5. Stop Ollama service"
read -p "Choose option [1-5]: " choice

case $choice in
    1) 
        echo "Installed models:"
        ollama list
        ;;
    2) 
        echo "Popular small models:"
        echo "- llama3.2:1b (1.3GB)"
        echo "- llama3.2:3b (2.0GB)"
        echo "- phi3:mini (2.3GB)"
        echo "- qwen2.5:1.5b (0.9GB)"
        echo ""
        read -p "Enter model name (e.g., llama3.2:3b): " model_name
        if [ ! -z "$model_name" ]; then
            ollama pull "$model_name"
        fi
        ;;
    3)
        echo "Installed models:"
        ollama list
        read -p "Enter model name to remove: " model_name
        if [ ! -z "$model_name" ]; then
            ollama rm "$model_name"
        fi
        ;;
    4)
        echo "Starting Ollama service..."
        ollama serve &
        ;;
    5)
        echo "Stopping Ollama service..."
        pkill ollama
        ;;
    *)
        echo "Invalid option"
        ;;
esac