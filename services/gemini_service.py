import os
import json
import google.generativeai as genai
from PIL import Image
from typing import Dict, Any, Optional

class GeminiService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set")
        
        genai.configure(api_key=api_key)
        # Using gemini-1.5-flash which is the stable version with broad knowledge
        self.model = genai.GenerativeModel('gemini-2.5-flash')

    def _parse_json_response(self, response_text: str) -> Dict[str, Any]:
        """
        Helper to extract and parse JSON from Gemini response.
        """
        text = response_text.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            # Fallback for when Gemini doesn't return clean JSON
            raise Exception(f"Failed to parse AI response as JSON: {text[:100]}...")

    def extract_book_details_from_text(self, text_content: str) -> Dict[str, Any]:
        """
        Extracts book title, author, genre, and published year from raw text.
        """
        try:
            prompt = f"""
            Analyze the following text which contains information about a book (it might be OCR text from a cover or index page). 
            Extract or identify the following details:
            
            * title: The main title of the book.
            * author: The primary author(s).
            * published_year: The year the book was first published (4-digit year).
            * genre: The primary genre (e.g., Fantasy, Mystery, Science Fiction, Non-fiction, etc.).
            * subtitle: Optional secondary title if present.
            * isbn: The ISBN-10 or ISBN-13 code if available.
            
            Text to analyze:
            ---
            {text_content}
            ---
            
            Special Instructions:
            1. The text might be messy or fragmented. Use your knowledge of books to correct any OCR errors or identify the book if only partial info is available.
            2. If you recognize the book, fill in ALL fields (especially genre, published_year, and isbn) from your internal knowledge even if the information is missing from the provided text. 
            3. For ISBN, provide the ISBN-13 of the original or most common edition.
            4. Return null only if the information is completely unknown to you.
            
            Return ONLY valid JSON in this format:
            {{
              "title": "string or null",
              "author": "string or null",
              "published_year": "string or null",
              "genre": "string or null",
              "subtitle": "string or null",
              "isbn": "string or null"
            }}
            """
            
            response = self.model.generate_content(prompt)
            data = self._parse_json_response(response.text)
            
            return {
                "title": data.get("title"),
                "author": data.get("author"),
                "published_year": data.get("published_year"),
                "genre": data.get("genre"),
                "subtitle": data.get("subtitle"),
                "isbn": data.get("isbn")
            }
            
        except Exception as e:
            raise Exception(f"Gemini text extraction failed: {str(e)}")


