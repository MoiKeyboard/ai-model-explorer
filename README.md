# Subject Expert GUI

A unified interface for exploring AWS Bedrock and local Ollama models with an AI Subject Expert guide.

## Features

- **Unified Interface**: View AWS Bedrock and Ollama models side-by-side
- **Subject Expert**: AI agent specialized in explaining model differences and CS concepts
- **Model Comparison**: Compare cloud vs local models with expert guidance
- **Easy Setup**: One-command installation with Ollama integration

## Prerequisites

### AWS Bedrock Access
To view AWS Bedrock models, you need:
- AWS account with Bedrock access
- AWS credentials configured (one of):
  - AWS CLI: `aws configure`
  - Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
  - IAM role (if running on EC2)
  - AWS profile in `~/.aws/credentials`

### Ollama (Optional)
- Ollama will be installed automatically via `run.sh`
- Or install manually: `curl -fsSL https://ollama.ai/install.sh | sh`

## Quick Start

```bash
# Quick setup with Ollama
./run.sh
# Choose option 3: Setup Ollama + Run

# Or manual setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run unified_gui.py --server.port 8082
```

## Access

- **Unified GUI**: `https://d17hlox467qy3j.cloudfront.net/proxy/8082/`
- **Flask Alternative**: `https://d17hlox467qy3j.cloudfront.net/proxy/9000/`

## Project Structure

```
hackathon/
├── pvc/                    # Ollama models storage (gitignored)
├── unified_gui.py          # Main interface
├── subject_expert.py       # AI expert agent
├── run.sh                  # Quick launcher
├── manage_ollama.sh        # Ollama model manager
├── simple_web.py           # Flask alternative
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## Usage

### Model Exploration
- **Bedrock Tab**: Browse all available AWS Bedrock models
- **Ollama Tab**: View local Ollama models with sizes
- **Ask Expert**: Click buttons to learn about specific models
- **Chat**: Ask questions about models, comparisons, or CS topics

### Sample Questions
- "Compare Claude vs Llama models"
- "Which model is best for code generation?"
- "Explain the trade-offs between cloud and local models"
- "What is transformer architecture?"

## Managing Ollama Models

### Using the Manager
```bash
./manage_ollama.sh
```

### Manual Commands
```bash
export OLLAMA_MODELS="$(pwd)/pvc"
ollama pull phi3:mini
ollama pull qwen2.5:1.5b
```

### Popular Models
- **llama3.2:1b** (1.3GB) - Very fast, basic tasks
- **llama3.2:3b** (2.0GB) - Good balance of speed/quality  
- **phi3:mini** (2.3GB) - Microsoft's efficient model
- **qwen2.5:1.5b** (0.9GB) - Alibaba's compact model

## Technical Details

- **Models Storage**: Local Ollama models stored in `pvc/` folder
- **Context Aware**: Subject expert knows about your available models
- **Real-time**: GUI updates instantly when models are added/removed
- **Cloud Integration**: Direct AWS Bedrock API integration
- **Fallback**: Works with Ollama-only if AWS credentials not available

## Troubleshooting

### No Bedrock Models Shown
- Verify AWS credentials: `aws sts get-caller-identity`
- Check Bedrock service availability in your region
- Ensure IAM permissions for Bedrock access

### No Ollama Models Shown
- Check if Ollama is running: `ollama list`
- Verify models in pvc folder: `ls pvc/`
- Restart Ollama service: `ollama serve`