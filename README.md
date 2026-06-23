# AI Utility API

## Overview

This project is a REST API application developed using FastAPI.

The application provides:

* Text Summarization API
* Text Translation API
* Email Generation API

## Features

* FastAPI Framework
* Request Validation using Pydantic
* Exception Handling
* Logging
* Environment Variables
* Interactive Swagger Documentation

## Installation

```bash
pip install -r requirements.txt
```

## Run Application

```bash
uvicorn main:app --reload
```

## API Endpoints

### GET /

Returns application status.

### POST /summarize

Request:

```json
{
  "text": "Long paragraph"
}
```

Response:

```json
{
  "summary": "Summarized text"
}
```

### POST /translate

Request:

```json
{
  "text": "Hello",
  "target_language": "hi"
}
```

Response:

```json
{
  "translated_text": "नमस्ते"
}
```

### POST /generate-email

Request:

```json
{
  "recipient": "Manager",
  "purpose": "Leave Request"
}
```

Response:

```json
{
  "generated_email": "Generated email content"
}
```

## API Documentation

Swagger UI:

http://127.0.0.1:8000/docs
