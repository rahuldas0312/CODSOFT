# Task 1 — Rule-Based Chatbot

A simple console chatbot built with Python that responds to user input using predefined rules and keyword matching.

## Overview

This chatbot uses a rule-based approach rather than machine learning. It recognizes specific phrases and keywords in user messages and returns fixed responses. It is designed as an introductory NLP project to demonstrate basic conversational logic.

## Features

- Greeting detection (`hello`, `hi`)
- Identity and capability responses
- Graceful exit with `bye`
- Fallback message for unrecognized input

## Requirements

- Python 3.6 or higher
- No external dependencies

## How to Run

```bash
python chatbot.py
```

## Example Interaction

```
User(You): hello
Bot: Hi!!

User(You): who are you?
Bot: I am a rule-based chatbot.

User(You): what do you do?
Bot: I give response to your question.

User(You): bye
Bot: Goodbye!!
```

## Supported Inputs

| Input | Response |
|-------|----------|
| `hello`, `hi` | Greeting |
| `who are you?` | Bot identity |
| `what do you do?` | Bot description |
| `bye` | Exit message |
| Anything else | Invalid input message |

## Project Structure

```
Task 1 - Chatbot/
├── chatbot.py    # Main chatbot script
└── README.md
```
