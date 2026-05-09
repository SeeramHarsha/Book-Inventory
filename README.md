# Book Detail Extraction API

A production-ready Flask API that extracts book details (title, author, subtitle) from a front cover image using Google Gemini Vision.

## Prerequisites

- Python 3.9+
- Google Gemini API Key (Get it from [Google AI Studio](https://aistudio.google.com/))

## Setup

1. **Clone or download this project.**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   - Rename `.env.example` to `.env` (or create a new `.env` file).
   - Add your Gemini API Key:
     ```
     GEMINI_API_KEY=your_actual_api_key_here
     ```

## Running the Server

Start the Flask server:
```bash
python app.py
```
The server will run on `http://localhost:5000`.

## API Usage

### Extract Book Details

**Endpoint:** `POST /extract-book`

**Content-Type:** `multipart/form-data`

**Parameters:**
- `image`: The image file of the book cover (supported: png, jpg, jpeg, webp).

#### Example Request (cURL)

```bash
curl -X POST -F "image=@/path/to/your/book-cover.jpg" http://localhost:5000/extract-book
```

#### Success Response

```json
{
  "success": true,
  "data": {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "subtitle": null
  }
}
```

#### Error Response

```json
{
  "success": false,
  "error": "Invalid file type. Supported: png, jpg, jpeg, webp"
}
```

## Project Structure

- `app.py`: Main Flask application and route definitions.
- `services/gemini_service.py`: Logic for Gemini Vision analysis.
- `requirements.txt`: Project dependencies.
- `.env`: Configuration for API keys.
