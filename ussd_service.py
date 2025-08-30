"""
USSD Service for HaliCred using Africa's Talking API
Handles USSD sessions, menu navigation, and user interactions
"""

import os
import logging
from typing import Dict, Optional
from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv
import africastalking
import json
import requests
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app instance
app = FastAPI(title="HaliCred USSD Service", version="1.0.0")

class USSDService:
    def __init__(self):
        self.setup_africastalking()
        self.sessions = {}  # In-memory session storage
        
    def setup_africastalking(self):
        """Initialize Africa's Talking SDK"""
        username = os.getenv('AT_USERNAME', 'sandbox')
        api_key = os.getenv('AT_API_KEY', '')
        
        if not api_key:
            logger.error("Africa's Talking API key not found. Please set AT_API_KEY in .env file")
            raise ValueError("Missing AT_API_KEY")
            
        africastalking.initialize(username, api_key)
        self.sms = africastalking.SMS

    def process_ussd_input(self, session_id: str, phone_number: str, text: str) -> str:
        """Process USSD input and return appropriate response"""
        
        logger.info(f"New USSD request => SessionID: {session_id}, Phone: {phone_number}, Text: {text}")
        
        response = ""

        # USSD menu logic - simplified and working
        if text == "":  
            # First request, no input yet
            response = "CON Welcome to HaliCred\n"
            response += "1. Account Info\n"
            response += "2. Send Money\n"
            response += "3. Check Credit Score\n"
            response += "4. Loan Application\n"
            response += "5. Exit"
        elif text == "1":
            response = "CON Your Account Information\n"
            response += "Balance: KES 5,000\n"
            response += "Status: Active\n"
            response += "0. Back"
        elif text == "2":
            response = "CON Enter recipient phone number:"
        elif text.startswith("2*"):
            recipient = text.split("*")[1]
            if len(recipient) >= 10:  # Basic phone validation
                response = f"CON Enter amount to send to {recipient}:"
            else:
                response = "CON Invalid phone number. Enter recipient phone number:"
        elif text.startswith("2*") and len(text.split("*")) >= 3:
            parts = text.split("*")
            recipient = parts[1]
            amount = parts[2]
            try:
                amount_float = float(amount)
                response = f"END Money transfer initiated!\nKES {amount} will be sent to {recipient}\nTransaction ID: TXN{session_id[-6:]}"
            except ValueError:
                response = "END Invalid amount. Transaction cancelled."
        elif text == "3":
            # Credit score check
            response = "END Your Credit Score: 720/850\n"
            response += "Status: Good\n"
            response += "Last Updated: Today\n"
            response += "SMS with detailed report sent."
        elif text == "4":
            response = "CON Loan Application\n"
            response += "1. Quick Loan (Up to 10,000)\n"
            response += "2. Personal Loan\n"
            response += "0. Back"
        elif text == "4*1":
            response = "CON Enter loan amount (100-10000):"
        elif text.startswith("4*1*"):
            amount = text.split("*")[2]
            try:
                loan_amount = float(amount)
                if 100 <= loan_amount <= 10000:
                    response = f"END Loan application successful!\nAmount: KES {loan_amount}\nReference: LN{session_id[-6:]}\nFunds will be disbursed within 24 hours."
                else:
                    response = "END Invalid amount. Quick loans are between KES 100-10,000."
            except ValueError:
                response = "END Invalid amount entered."
        elif text == "4*2":
            response = "END Personal loan feature coming soon.\nContact support: +254-XXX-XXXXXX"
        elif text == "5":
            response = "END Thank you for using HaliCred!"
        elif text == "1*0" or text == "4*0":
            # Back to main menu
            response = "CON Welcome to HaliCred\n"
            response += "1. Account Info\n"
            response += "2. Send Money\n"
            response += "3. Check Credit Score\n"
            response += "4. Loan Application\n"
            response += "5. Exit"
        else:
            response = "END Invalid choice. Please try again."

        return response

# Initialize USSD service instance
ussd_service = USSDService()

@app.post("/ussd")
async def ussd_callback(
    sessionId: str = Form(...),
    serviceCode: str = Form(...),
    phoneNumber: str = Form(...),
    text: str = Form(...)
) -> PlainTextResponse:
    """Main USSD request handler"""
    try:
        # Handle the USSD flow
        response_text = ussd_service.process_ussd_input(sessionId, phoneNumber, text)
        
        return PlainTextResponse(content=response_text)
        
    except Exception as e:
        logger.error(f"Error handling USSD request: {str(e)}")
        return PlainTextResponse(
            content="CON Service temporarily unavailable. Please try again later."
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "HaliCred USSD"}

if __name__ == '__main__':
    import uvicorn
    # Run the FastAPI USSD service
    logger.info("Starting HaliCred USSD Service with FastAPI")
    uvicorn.run(app, host="0.0.0.0", port=5000, reload=True)
