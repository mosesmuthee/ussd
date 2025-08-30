#!/usr/bin/env python3
"""
HaliCred USSD Service Runner
Simple script to start the USSD service with FastAPI
"""

import sys
import os
import uvicorn
from config import config, Config

def main():
    """Main entry point for the USSD service"""
    try:
        # Validate configuration
        Config.validate_config()
        
        # Get environment
        env = os.getenv('FLASK_ENV', 'development')
        app_config = config.get(env, config['default'])
        
        print(f"Starting HaliCred USSD Service (FastAPI) in {env} mode...")
        print(f"Host: {app_config.HOST}")
        print(f"Port: {app_config.PORT}")
        print(f"Debug: {app_config.DEBUG}")
        print("-" * 50)
        
        # Run FastAPI with uvicorn
        uvicorn.run(
            "ussd_service:app",
            host=app_config.HOST,
            port=app_config.PORT,
            reload=app_config.DEBUG,
            log_level="info" if app_config.DEBUG else "warning"
        )
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please check your .env file and ensure all required variables are set.")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting USSD service: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
