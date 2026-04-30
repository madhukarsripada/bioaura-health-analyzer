import os
import json
import logging
from typing import Dict, Any, Optional

# In a real environment, we would use the official openai package.
# import openai

# Configure logging to track API interactions and errors
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMEngine:
    """
    Core engine for handling communication with the LLM.
    Responsible for prompt construction, response parsing, validation, and error handling.
    """
    
    def __init__(self):
        # We load the API key from environment variables (replacing hardcoded secrets)
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            logger.warning("OPENAI_API_KEY is not set. Operating in mock mode.")

    def construct_prompt(self, user_biometrics: Dict[str, Any]) -> str:
        """
        Constructs the prompt for the LLM.
        
        PROMPT CONSTRUCTION:
        1. We establish a clear, authoritative persona for the LLM (Executive Health Advisor).
        2. We inject the user's structured health data (e.g., lipid panels, cortisol).
        3. We explicitly define the expected output format as a strict JSON schema.
           This reduces hallucinations and ensures the frontend dashboard can parse the result.
        """
        system_context = (
            "You are an elite executive health advisor. Your job is to translate complex "
            "biometric data into plain-language, actionable risk summaries for busy tech executives."
        )
        
        # We serialize the biometric data into a readable format for the LLM
        data_payload = json.dumps(user_biometrics, indent=2)
        
        instruction = (
            "Analyze the following health data. Identify any high-risk vectors that could impact "
            "long-term performance or longevity. \n\n"
            f"DATA:\n{data_payload}\n\n"
            "OUTPUT FORMAT:\n"
            "You MUST return a valid JSON object matching this exact schema:\n"
            "{\n"
            '  "summary": "1-2 sentence high-level overview",\n'
            '  "risk_level": "Low" | "Medium" | "High",\n'
            '  "key_insights": [{"marker": "String", "insight": "String", "action": "String"}]\n'
            "}"
        )
        
        return f"{system_context}\n\n{instruction}"

    def parse_and_validate(self, llm_response_text: str) -> Dict[str, Any]:
        """
        Parses and validates the string response from the LLM.
        
        RESPONSE PARSING AND VALIDATION:
        1. We attempt to parse the raw string into a JSON object.
        2. We validate that all required keys are present to prevent frontend crashes.
        3. If the schema is invalid, we raise a ValueError to trigger our error handling flow.
        """
        try:
            # Step 1: Parse the JSON. The LLM might wrap it in markdown code blocks,
            # so we strip potential markdown formatting first.
            cleaned_text = llm_response_text.strip().removeprefix("```json").removesuffix("```").strip()
            parsed_data = json.loads(cleaned_text)
            
            # Step 2: Validate the required fields
            required_keys = {"summary", "risk_level", "key_insights"}
            if not required_keys.issubset(parsed_data.keys()):
                missing = required_keys - parsed_data.keys()
                raise ValueError(f"Missing required keys in LLM response: {missing}")
                
            return parsed_data
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON from LLM: {e}")
            raise ValueError("LLM returned malformed JSON.") from e

    def generate_report(self, user_biometrics: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Main orchestration method tying prompt generation, API calling, and parsing together.
        
        ERROR HANDLING:
        - If the LLM returns something unexpected (e.g., malformed JSON, timeout),
          we catch the exception, log it, and return a safe fallback response.
        - This ensures the executive dashboard degrades gracefully instead of crashing.
        """
        prompt = self.construct_prompt(user_biometrics)
        
        try:
            # In a real implementation, we would make the network call here:
            # response = openai.ChatCompletion.create(
            #     model="gpt-4",
            #     messages=[{"role": "user", "content": prompt}],
            #     temperature=0.2 # Low temperature for more deterministic outputs
            # )
            # raw_text = response.choices[0].message.content
            
            # MOCK RESPONSE for demonstration purposes:
            raw_text = '''{
                "summary": "Overall metabolic health is stable, but elevated cortisol indicates acute stress.",
                "risk_level": "Medium",
                "key_insights": [
                    {"marker": "Cortisol", "insight": "Levels are 20% above optimal range.", "action": "Implement morning sunlight exposure and delay caffeine."}
                ]
            }'''
            
            # Parse and validate the response
            validated_data = self.parse_and_validate(raw_text)
            return validated_data
            
        except Exception as e:
            # ERROR HANDLING: Catch-all for API failures or parsing errors
            logger.error(f"Error during report generation: {str(e)}")
            
            # Fallback mechanism so the frontend has something to display
            return {
                "summary": "We were unable to process your health data at this time due to a system error. Our engineers have been notified.",
                "risk_level": "Unknown",
                "key_insights": []
            }

# Example usage
if __name__ == "__main__":
    engine = LLMEngine()
    sample_data = {
        "age": 42,
        "hba1c": 5.4,
        "fasting_glucose": 95,
        "cortisol_am": 22.5
    }
    
    print("Generating report...")
    report = engine.generate_report(sample_data)
    print(json.dumps(report, indent=2))
