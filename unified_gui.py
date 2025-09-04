#!/usr/bin/env python3
import boto3
import streamlit as st
import requests
from botocore.exceptions import ClientError
from subject_expert import subject_expert

def get_bedrock_models():
    """Get list of available Bedrock models"""
    try:
        bedrock = boto3.client('bedrock', region_name='us-east-1')
        response = bedrock.list_foundation_models()
        return response['modelSummaries']
    except ClientError as e:
        st.error(f"Error accessing Bedrock: {e}")
        return []

def get_ollama_models():
    """Get list of available Ollama models"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            return response.json().get('models', [])
    except:
        pass
    return []

def main():
    st.title("AI Models & Subject Expert")
    
    # Create two columns
    col1, col2 = st.columns([1, 1])
    
    # Left column: Models
    with col1:
        st.header("Available Models")
        
        if st.button("Refresh Models"):
            st.rerun()
        
        # Tabs for different providers
        tab1, tab2 = st.tabs(["Bedrock", "Ollama"])
        
        with tab1:
            with st.spinner("Loading Bedrock models..."):
                bedrock_models = get_bedrock_models()
            
            if bedrock_models:
                st.write(f"Found {len(bedrock_models)} Bedrock models")
                
                model_names = [f"{m['modelName']} ({m['providerName']})" for m in bedrock_models]
                selected_idx = st.selectbox("Select Bedrock model:", 
                                          range(len(model_names)), 
                                          format_func=lambda x: model_names[x],
                                          key="bedrock_select")
                
                if selected_idx is not None:
                    model = bedrock_models[selected_idx]
                    st.write("**Model ID:**", model['modelId'])
                    st.write("**Provider:**", model.get('providerName', 'N/A'))
                    st.write("**Input:**", ', '.join(model.get('inputModalities', [])))
                    st.write("**Output:**", ', '.join(model.get('outputModalities', [])))
                    
                    if st.button(f"Ask Expert about {model['modelName']}", key="bedrock_ask"):
                        question = f"Explain the {model['modelName']} model (ID: {model['modelId']}) from {model.get('providerName', 'Unknown')} provider. What are its capabilities, use cases, input/output modalities, and how does it compare to other available models?"
                        if "expert_messages" not in st.session_state:
                            st.session_state.expert_messages = []
                        st.session_state.expert_messages.append({"role": "user", "content": question})
            else:
                st.warning("No Bedrock models found")
        
        with tab2:
            with st.spinner("Loading Ollama models..."):
                ollama_models = get_ollama_models()
            
            if ollama_models:
                st.write(f"Found {len(ollama_models)} Ollama models")
                
                model_names = [m['name'] for m in ollama_models]
                selected_model = st.selectbox("Select Ollama model:", model_names, key="ollama_select")
                
                if selected_model:
                    selected_ollama = next(m for m in ollama_models if m['name'] == selected_model)
                    st.write("**Model:**", selected_ollama['name'])
                    st.write("**Size:**", selected_ollama.get('size', 'Unknown'))
                    st.write("**Modified:**", selected_ollama.get('modified_at', 'Unknown'))
                    
                    if st.button(f"Ask Expert about {selected_model}", key="ollama_ask"):
                        question = f"Explain the {selected_model} model from Ollama (size: {selected_ollama.get('size', 'Unknown')}). What are its capabilities, use cases, and how does it compare to cloud-based models like those available in AWS Bedrock?"
                        if "expert_messages" not in st.session_state:
                            st.session_state.expert_messages = []
                        st.session_state.expert_messages.append({"role": "user", "content": question})
            else:
                st.warning("No Ollama models found. Is Ollama running on localhost:11434?")
    
    # Right column: Subject Expert Chat
    with col2:
        st.header("Subject Expert Chat")
        
        # Initialize chat history
        if "expert_messages" not in st.session_state:
            st.session_state.expert_messages = []
        
        # Display chat messages
        for message in st.session_state.expert_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask about Bedrock models or CS topics..."):
            # Add user message
            st.session_state.expert_messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get expert response with model context
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        # Add model context to the prompt
                        bedrock_models = get_bedrock_models()
                        ollama_models = get_ollama_models()
                        
                        context = f"Available models context:\n"
                        if bedrock_models:
                            context += f"AWS Bedrock models ({len(bedrock_models)}): "
                            context += ", ".join([f"{m['modelName']} ({m['providerName']})" for m in bedrock_models[:5]])
                            if len(bedrock_models) > 5:
                                context += f" and {len(bedrock_models)-5} more"
                            context += "\n"
                        if ollama_models:
                            context += f"Ollama models ({len(ollama_models)}): "
                            context += ", ".join([m['name'] for m in ollama_models])
                            context += "\n"
                        
                        enhanced_prompt = f"{context}\nUser question: {prompt}"
                        
                        response = subject_expert(enhanced_prompt)
                        st.markdown(str(response))
                        st.session_state.expert_messages.append({"role": "assistant", "content": str(response)})
                    except Exception as e:
                        error_msg = f"Error: {str(e)}"
                        st.error(error_msg)
                        st.session_state.expert_messages.append({"role": "assistant", "content": error_msg})

if __name__ == "__main__":
    main()