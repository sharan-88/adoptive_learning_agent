import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from typing import List, Optional
from . import config

class GoogleLLMService:
    """Service for interacting with Google's Gemini LLM"""
    
    def __init__(self):
        """Initialize the Google LLM service"""
        if not config.config.GOOGLE_API_KEY:
            raise ValueError("Google API key is required")
        
        # Configure Google AI
        genai.configure(api_key=config.config.GOOGLE_API_KEY)
        
        # Initialize LangChain Google Generative AI
        self.llm = ChatGoogleGenerativeAI(
            model=config.config.GOOGLE_MODEL,
            google_api_key=config.config.GOOGLE_API_KEY,
            temperature=0.7,
            max_output_tokens=2048,
            convert_system_message_to_human=True
        )
        
        # Initialize the output parser
        self.output_parser = StrOutputParser()
        
        # Create a chat prompt template
        self.chat_prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful AI assistant. Provide clear, accurate, and helpful responses to user queries."),
            ("human", "{input}")
        ])
        
        # Create the chain
        self.chain = self.chat_prompt | self.llm | self.output_parser
    
    async def generate_response(self, message: str, conversation_history: Optional[List] = None) -> str:
        """
        Generate a response using the Google LLM
        
        Args:
            message: The user's message
            conversation_history: Optional conversation history for context
            
        Returns:
            Generated response from the LLM
        """
        try:
            # Prepare the input with context if available
            input_data = {"input": message}
            
            if conversation_history:
                # Add conversation history to provide context
                context = "\n".join([f"{msg.role}: {msg.content}" for msg in conversation_history[-5:]])  # Last 5 messages
                input_data["input"] = f"Context:\n{context}\n\nUser: {message}"
            
            # Generate response
            response = await self.chain.ainvoke(input_data)
            return response
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return f"I apologize, but I encountered an error while processing your request: {str(e)}"
    
    def get_model_info(self) -> dict:
        """Get information about the current model"""
        return {
            "model": config.config.GOOGLE_MODEL,
            "provider": "Google",
            "max_tokens": 2048,
            "temperature": 0.7
        }
    
    def health_check(self) -> bool:
        """Check if the LLM service is healthy"""
        try:
            # Try to make a simple call to test connectivity
            test_response = self.llm.invoke("Hello")
            return True
        except Exception:
            return False
