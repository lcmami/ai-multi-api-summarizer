# AI Multi-API Text Summarizer

## Overview

This project is a simple text summarization tool built with Python.
It uses multiple AI APIs to generate bullet-point summaries in Traditional Chinese.

If one API fails (e.g., quota limit or service unavailable), the system automatically switches to another available provider.

---

## Features

* Summarize text into bullet points
* Supports multiple AI APIs:

  * Hugging Face
  * Google Gemini
  * OpenRouter
* Automatic fallback when API fails
* Environment variable management with `.env`
* Simple CLI interface

---

## Project Structure

```text
main.py
providers/
  ¢u¢w huggingface_provider.py
  ¢u¢w gemini_provider.py
  ¢|¢w openrouter_provider.py
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Setup

Create a `.env` file:

```env
GEMINI_API_KEY=your_key
HF_API_KEY=your_key
OPENROUTER_API_KEY=your_key
```

---

## Usage

```bash
python main.py
```

Enter your text and the program will return a summarized result.

---

## Example

**Input:**

```
Artificial intelligence is changing education and healthcare. Companies are focusing on efficiency, cost, and data security.
```

**Output:**

```
1. AI is transforming education and healthcare
2. Companies focus on improving efficiency
3. Cost reduction and data security are key priorities
```

---

## Notes

* API keys are required to run this project
* Free-tier APIs may have rate limits or availability issues

---

## Author

This project is built for learning and practicing API integration and system design.
