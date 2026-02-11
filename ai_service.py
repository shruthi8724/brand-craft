import httpx
import os
import json
import base64
import asyncio
from typing import List, Dict, Optional
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger(__name__)

# API Configuration
HF_API_KEY = os.getenv("HF_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not HF_API_KEY:
    raise ValueError("HF_API_KEY must be set in .env file")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY must be set in .env file")

# API Endpoints
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
HF_IBM_GRANITE_URL = "https://api-inference.huggingface.co/models/ibm-granite/granite-3.0-8b-instruct"
HF_SDXL_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

class AIServiceError(Exception):
    """Custom exception for AI service errors."""
    pass

class AIService:
    """Service for all AI integrations with error handling and retries."""
    
    @staticmethod
    async def _retry_request(func, max_retries: int = 3, delay: float = 1.0):
        """Retry a request with exponential backoff."""
        for attempt in range(max_retries):
            try:
                return await func()
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                wait_time = delay * (2 ** attempt)
                logger.warning(f"Request failed (attempt {attempt + 1}/{max_retries}): {e}. Retrying in {wait_time}s...")
                await asyncio.sleep(wait_time)
    
    @staticmethod
    async def call_groq(
        messages: List[Dict],
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        """Call Groq LLaMA API with error handling."""
        async def make_request():
            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "llama-3.3-70b-versatile",
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            async with httpx.AsyncClient(timeout=90.0) as client:
                response = await client.post(GROQ_API_URL, headers=headers, json=payload)
                
                if response.status_code != 200:
                    error_detail = response.text
                    raise AIServiceError(f"Groq API error ({response.status_code}): {error_detail}")
                
                result = response.json()
                if "choices" not in result or len(result["choices"]) == 0:
                    raise AIServiceError("Invalid response from Groq API")
                
                return result["choices"][0]["message"]["content"]
        
        try:
            return await AIService._retry_request(make_request)
        except Exception as e:
            logger.error(f"Groq API call failed: {e}")
            raise AIServiceError(f"Failed to generate content: {str(e)}")
    
    @staticmethod
    async def call_ibm_granite(prompt: str, max_tokens: int = 500) -> str:
        """Call IBM Granite model via Hugging Face."""
        async def make_request():
            headers = {
                "Authorization": f"Bearer {HF_API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "inputs": prompt,
                "parameters": {
                    "max_new_tokens": max_tokens,
                    "temperature": 0.7,
                    "return_full_text": False,
                    "do_sample": True
                },
                "options": {
                    "wait_for_model": True
                }
            }
            
            async with httpx.AsyncClient(timeout=90.0) as client:
                response = await client.post(HF_IBM_GRANITE_URL, headers=headers, json=payload)
                
                if response.status_code != 200:
                    error_detail = response.text
                    raise AIServiceError(f"IBM Granite API error ({response.status_code}): {error_detail}")
                
                result = response.json()
                
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get("generated_text", "").strip()
                elif isinstance(result, dict) and "generated_text" in result:
                    return result["generated_text"].strip()
                else:
                    raise AIServiceError("Invalid response format from IBM Granite")
        
        try:
            return await AIService._retry_request(make_request)
        except Exception as e:
            logger.error(f"IBM Granite API call failed: {e}")
            raise AIServiceError(f"Failed to process request: {str(e)}")
    
    @staticmethod
    async def generate_logo_sdxl(prompt: str) -> str:
        """Generate logo using Stable Diffusion XL."""
        async def make_request():
            headers = {
                "Authorization": f"Bearer {HF_API_KEY}"
            }
            
            payload = {
                "inputs": prompt,
                "options": {
                    "wait_for_model": True
                }
            }
            
            async with httpx.AsyncClient(timeout=180.0) as client:
                response = await client.post(HF_SDXL_URL, headers=headers, json=payload)
                
                if response.status_code != 200:
                    error_detail = response.text
                    raise AIServiceError(f"SDXL API error ({response.status_code}): {error_detail}")
                
                # Return base64 encoded image
                image_bytes = response.content
                base64_image = base64.b64encode(image_bytes).decode('utf-8')
                return f"data:image/png;base64,{base64_image}"
        
        try:
            return await AIService._retry_request(make_request, max_retries=2)
        except Exception as e:
            logger.error(f"SDXL API call failed: {e}")
            raise AIServiceError(f"Failed to generate logo: {str(e)}")
    
    @staticmethod
    async def generate_brand_names(idea: str, industry: Optional[str] = None) -> List[str]:
        """Generate 10 brand names using Groq."""
        industry_context = f" in the {industry} industry" if industry else ""
        
        messages = [
            {
                "role": "system",
                "content": "You are a creative branding expert. Generate unique, memorable brand names."
            },
            {
                "role": "user",
                "content": f"""Generate exactly 10 unique brand names for this business idea{industry_context}:

{idea}

Requirements:
- Short and memorable (1-3 words)
- Easy to pronounce
- Modern and professional
- Suitable for India market

Output format: Return ONLY the 10 names, one per line, no numbering."""
            }
        ]
        
        try:
            result = await AIService.call_groq(messages, temperature=0.9, max_tokens=200)
            names = [name.strip() for name in result.strip().split('\n') if name.strip() and len(name.strip()) > 1]
            # Ensure we have exactly 10 names
            names = names[:10]
            if len(names) < 10:
                names.extend([f"Brand{i}" for i in range(len(names) + 1, 11)])
            return names
        except Exception as e:
            logger.error(f"Brand name generation failed: {e}")
            # Fallback names
            return [f"BrandName{i}" for i in range(1, 11)]
    
    @staticmethod
    async def generate_taglines(
        brand_name: str,
        industry: str,
        values: Optional[str] = None
    ) -> List[str]:
        """Generate 3 taglines using Groq."""
        values_context = f"\nBrand Values: {values}" if values else ""
        
        messages = [
            {
                "role": "system",
                "content": "You are an expert copywriter creating memorable taglines."
            },
            {
                "role": "user",
                "content": f"""Create exactly 3 taglines for:

Brand: {brand_name}
Industry: {industry}{values_context}

Requirements:
- Concise (5-8 words)
- Memorable and impactful
- Emotionally resonant

Output format: Return ONLY the 3 taglines, one per line."""
            }
        ]
        
        try:
            result = await AIService.call_groq(messages, temperature=0.8, max_tokens=150)
            taglines = [tag.strip() for tag in result.strip().split('\n') if tag.strip() and len(tag.strip()) > 5]
            taglines = taglines[:3]
            if len(taglines) < 3:
                taglines.extend([f"Tagline for {brand_name}" for _ in range(3 - len(taglines))])
            return taglines
        except Exception as e:
            logger.error(f"Tagline generation failed: {e}")
            return [
                f"Leading {industry} Solutions",
                f"Your Trusted {industry} Partner",
                f"Excellence in {industry}"
            ]
    
    @staticmethod
    async def generate_logo(brand_name: str, style: str, color: str) -> Dict[str, str]:
        """Generate logo using SDXL."""
        prompt = f"""professional logo design, {brand_name} brand, {style} style, {color} color scheme, 
vector art, minimalist, clean, modern, high quality, centered, white background, 
corporate identity, simple, memorable, business logo, flat design"""
        
        try:
            logo_url = await AIService.generate_logo_sdxl(prompt)
            return {
                "logo_url": logo_url,
                "prompt_used": prompt
            }
        except Exception as e:
            logger.error(f"Logo generation failed: {e}")
            # Return placeholder
            return {
                "logo_url": "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgZmlsbD0iIzY2NjZmMSIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBmb250LXNpemU9IjI0IiBmaWxsPSJ3aGl0ZSIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZHk9Ii4zZW0iPkxvZ288L3RleHQ+PC9zdmc+",
                "prompt_used": prompt
            }
    
    @staticmethod
    async def branding_chat(message: str, brand_context: Optional[str] = None) -> str:
        """AI branding assistant using IBM Granite."""
        context_text = f"\n\nBrand Context: {brand_context}" if brand_context else ""
        
        prompt = f"""You are an expert branding consultant. Provide helpful, actionable advice.

Question: {message}{context_text}

Provide a helpful response (2-3 paragraphs):"""
        
        try:
            response = await AIService.call_ibm_granite(prompt, max_tokens=400)
            return response if response else "I'm here to help with your branding questions. Could you please provide more details?"
        except Exception as e:
            logger.error(f"Chat failed: {e}")
            return "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
    
    @staticmethod
    async def summarize_text(text: str) -> str:
        """Summarize text using IBM Granite."""
        prompt = f"""Summarize this text concisely (3-4 sentences):

{text[:3000]}

Summary:"""
        
        try:
            summary = await AIService.call_ibm_granite(prompt, max_tokens=300)
            return summary if summary else "Unable to generate summary."
        except Exception as e:
            logger.error(f"Summarization failed: {e}")
            return "Unable to generate summary at this time. Please try again."
    
    @staticmethod
    async def estimate_launch_cost(
        brand_name: str,
        industry: str,
        launch_timeline: str
    ) -> Dict[str, any]:
        """Estimate brand launch cost using Groq."""
        messages = [
            {
                "role": "system",
                "content": "You are a business consultant providing cost estimates for brand launches in India (INR)."
            },
            {
                "role": "user",
                "content": f"""Estimate launch cost in India (INR ₹) for:

Brand: {brand_name}
Industry: {industry}
Timeline: {launch_timeline}

Provide realistic costs for:
1. Branding: ₹X
2. Marketing: ₹Y
3. Website: ₹Z
4. Legal: ₹W

Use realistic Indian market rates. Format as shown above."""
            }
        ]
        
        try:
            result = await AIService.call_groq(messages, temperature=0.5, max_tokens=400)
            
            # Parse costs with defaults
            breakdown = {
                "branding": 50000,
                "marketing": 100000,
                "website": 75000,
                "legal": 25000
            }
            
            for line in result.split('\n'):
                line = line.strip()
                if 'Branding:' in line or '1.' in line:
                    try:
                        breakdown['branding'] = float(''.join(filter(str.isdigit, line.split('₹')[-1])))
                    except:
                        pass
                elif 'Marketing:' in line or '2.' in line:
                    try:
                        breakdown['marketing'] = float(''.join(filter(str.isdigit, line.split('₹')[-1])))
                    except:
                        pass
                elif 'Website:' in line or '3.' in line:
                    try:
                        breakdown['website'] = float(''.join(filter(str.isdigit, line.split('₹')[-1])))
                    except:
                        pass
                elif 'Legal:' in line or '4.' in line:
                    try:
                        breakdown['legal'] = float(''.join(filter(str.isdigit, line.split('₹')[-1])))
                    except:
                        pass
            
            total_cost = sum(breakdown.values())
            
            return {
                "total_cost": total_cost,
                "breakdown": breakdown
            }
        except Exception as e:
            logger.error(f"Cost estimation failed: {e}")
            # Return default costs
            return {
                "total_cost": 250000,
                "breakdown": {
                    "branding": 50000,
                    "marketing": 100000,
                    "website": 75000,
                    "legal": 25000
                }
            }
