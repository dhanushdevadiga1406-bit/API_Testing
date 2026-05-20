# Groq Terminal Chatbot

A simple AI chatbot in the terminal using the Groq API and Python.

This project allows users to chat with an AI model directly from the command line.

---

## Features

- Terminal-based chatbot
- Uses Groq API
- Secure API key management with `.env`
- Continuous conversation loop
- Simple and beginner-friendly

---

## Project Structure

```text
project-folder/
│
├── groq_test.py
├── .env
├── README.md
```

---

## Requirements

- Python 3.8+
- Groq API Key

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository-name.git
```

Go into the project folder:

```bash
cd your-repository-name
```

Install dependencies:

```bash
pip install groq python-dotenv
```

---

## Setup

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_actual_api_key_here
```

You can get your API key from:

- https://console.groq.com

---

## Running the Program

Run the chatbot using:

```bash
python groq_test.py
```

---

## Example

```text
=== Groq AI Terminal Chat ===
Type 'exit' to quit

You: What is Python?

Groq: Python is a high-level programming language...
```

---

---

## License

This project is open-source and free to use.
