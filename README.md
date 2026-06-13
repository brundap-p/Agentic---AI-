# Agentic---AI-
Agentic AI Interview Question Generator using Ollama
This project is an AI-powered interview preparation tool that generates customized interview questions based on a user-specified job role or domain. The application utilizes a locally hosted Large Language Model (LLM) through Ollama to create relevant and role-specific interview questions without relying on external cloud APIs.

Users can enter a job domain such as Data Science, Machine Learning, Data Analyst, Python Developer, or Software Engineer, and the system generates interview questions tailored to that domain. The project demonstrates the practical application of Agentic AI concepts, prompt engineering, and local LLM deployment for real-world career preparation and learning.

The solution is lightweight, privacy-friendly, and cost-effective because all inference is performed locally through Ollama.

# Agentic AI Interview Question Generator

## Overview

The Agentic AI Interview Question Generator is a Python-based application that uses a locally running Large Language Model (LLM) via Ollama to generate domain-specific interview questions.

The user provides a job role or domain, and the AI agent dynamically generates relevant interview questions that can help candidates prepare for technical interviews.

This project demonstrates the integration of Agentic AI workflows with local LLMs for practical educational and career-oriented applications.

---

## Features

- Generate interview questions for any job role or domain
- Powered by a local LLM using Ollama
- No cloud API key required
- Fast and privacy-friendly execution
- Customizable number of interview questions
- Simple and easy-to-use interface
- Demonstrates Agentic AI and prompt engineering concepts

---

## Technologies Used

- Python
- Ollama
- Gemma Model (via Ollama)
- Requests Library

---

## Project Workflow

1. User enters a job role or domain.
2. The AI agent creates a structured prompt.
3. Ollama processes the prompt using the selected LLM.
4. The generated interview questions are returned to the user.
5. Questions are displayed in a readable format.

---

## Example Input

Job Role:Data Scientist

Number of Questions:10


## Example Output

Explain the difference between supervised and unsupervised learning.
What is feature engineering and why is it important?
How does cross-validation help in model evaluation?
What is overfitting and how can it be prevented?
Explain the bias-variance tradeoff.
