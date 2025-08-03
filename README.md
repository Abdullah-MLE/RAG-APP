# mini-rag

This is a simple project that uses the RAG (Retrieval-Augmented Generation) model to answer questions.

## What You Need

- Python version 3.8 or higher

## Step 1: Install Python using MiniConda

1. Download MiniConda from the [official website](https://docs.anaconda.com/free/miniconda/#quick-command-line-install).
2. Open your terminal or command prompt.
3. Create a new environment called `mini-rag`:
```

conda create -n mini-rag python=3.8

```
4. Activate the environment:
```

conda activate mini-rag

```

## Step 2: Set Up the Project

### Install Needed Python Packages

Inside the project folder, run this:
```

pip install -r requirements.txt

```

### Set Up Environment Variables

1. Copy the example settings file:
```

cp .env.example .env

```
2. Open the new `.env` file.
3. Add your API key and other settings there (for example: `OPENAI_API_KEY=your_key_here`).

That's it! You're ready to use the project.

---
(Optional) Setup you command line interface for better readability
```
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
conda activate rag-app
```

Run the FastAPI server
```
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```