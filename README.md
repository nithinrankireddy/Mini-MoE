# Mini-MoE 🚀
### A Lightweight, Local LLM Routing System

Mini-MoE is a lightweight, locally hosted, Mixture of Experts (MoE)-inspired LLM routing system that intelligently classifies software development requests and routes them to specialized language models based on their domain.

Instead of using a single language model for every task, Mini-MoE uses a routing mechanism to direct frontend and backend development requests to dedicated local models, providing a modular and resource-efficient approach to LLM orchestration.

## 🏗️ Architecture

```text
                 User Prompt
                      |
                      v
             +------------------+
             |   Python Router  |
             |   (router.py)    |
             +------------------+
                      |
                      v
             +------------------+
             |  Qwen Classifier |
             |  Task Detection  |
             +------------------+
                      |
              +-------+-------+
              |               |
              v               v
        FRONTEND           BACKEND
              |               |
              v               v
       +-------------+  +-------------+
       | Qwen 2.5    |  | SmolLM2     |
       | Coder 0.5B  |  | 360M        |
       +-------------+  +-------------+
              |               |
              +-------+-------+
                      |
                      v
                Generated Output
```

## ✨ Key Features

- **Intelligent Task Classification:** Classifies development requests into frontend and backend categories.
- **Specialized Model Routing:** Routes requests to dedicated language models based on task requirements.
- **Local LLM Inference:** Runs models locally without depending on external LLM APIs.
- **Lightweight Architecture:** Uses compact, quantized language models to reduce computational requirements.
- **Modular Design:** Separates classification, routing logic, and model inference.
- **Local API Communication:** Uses llama.cpp's OpenAI-compatible API endpoints for model interaction.

## 🧠 Models Used

| Component | Model | Configuration |
|---|---|---|
| Router / Classifier | Qwen 2.5 Coder Instruct | 0.5B · Q4_K_M |
| Frontend Expert | Qwen 2.5 Coder Instruct | 0.5B · Q4_K_M |
| Backend Expert | SmolLM2 Instruct | 360M · Q4_K_M |

The Qwen model handles task classification and frontend generation, while SmolLM2 handles backend generation.

## ⚙️ Technology Stack

- **Programming Language:** Python
- **LLM Inference:** llama.cpp
- **Models:** Qwen 2.5 Coder, SmolLM2
- **Communication:** HTTP / OpenAI-compatible API
- **Data Format:** JSON

## 📁 Project Structure

```text
Mini-MoE/
│
├── router.py
├── test_qwen.py
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/nithinrankireddy/Mini-MoE.git
cd Mini-MoE
```

### 2. Build llama.cpp

Follow the official llama.cpp installation and build instructions:

https://github.com/ggml-org/llama.cpp

### 3. Download the Required Models

Download the following GGUF models and place them inside the `models/` directory of your llama.cpp installation.

- Qwen 2.5 Coder 0.5B Instruct (Q4_K_M)
- SmolLM2 360M Instruct (Q4_K_M)

### 4. Start the Frontend Model Server

```bash
cd ~/llama.cpp

./build/bin/llama-server \
    -m ./models/qwen2.5-coder-0.5b-instruct-q4_k_m.gguf \
    --port 8001 \
    -c 2048 \
    -t 4
```

### 5. Start the Backend Model Server

Open another terminal:

```bash
cd ~/llama.cpp

./build/bin/llama-server \
    -m ./models/smollm2-360m-instruct-q4_k_m.gguf \
    --port 8002 \
    -c 2048 \
    -t 4
```

### 6. Run Mini-MoE

Open another terminal:

```bash
cd ~/model-router
python3 router.py
```

## 💻 Example Usage

```text
Enter your question: Create a responsive React navbar

Router decision: FRONTEND

Sending request to FRONTEND model...

--- ANSWER ---
[Frontend model generates the response]
```

Another example:

```text
Enter your question: Create a Flask REST API

Router decision: BACKEND

Sending request to BACKEND model...

--- ANSWER ---
[Backend model generates the response]
```

## 🔄 How It Works

1. The user submits a software development request.
2. The Python router sends the request to the Qwen model for classification.
3. The classifier identifies the request as FRONTEND or BACKEND.
4. Based on the classification, the router selects the corresponding specialized model.
5. The selected model processes the original request.
6. The generated response is displayed to the user.

## 🎯 Project Objective

The objective of Mini-MoE is to explore intelligent LLM routing, specialized model selection, and local inference through a lightweight architecture.

It demonstrates how multiple compact language models can work together through a routing mechanism to handle different categories of software development tasks.

## 🔮 Future Improvements

- Add more specialized models for additional development domains.
- Introduce confidence-based routing and fallback mechanisms.
- Support automatic model selection based on task complexity.
- Improve classification accuracy for ambiguous requests.
- Implement dynamic expert selection.
- Add a web-based interface for interactive usage.
- Explore advanced MoE-inspired orchestration strategies.

## 👨‍💻 Author

**Nithin Rankireddy**

GitHub: [@nithinrankireddy](https://github.com/nithinrankireddy)

---

*Mini-MoE is an experimental, lightweight, MoE-inspired LLM routing project focused on local model orchestration and specialized task execution.*
