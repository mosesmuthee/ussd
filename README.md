# HaliCred USSD Service

A complete USSD service implementation using FastAPI and Africa's Talking API for HaliCred financial services.

## Features

- **Account Information**: Check balance and account status
- **Money Transfer**: Send money to other users with validation
- **Credit Score**: Check credit score and get detailed reports
- **Loan Application**: Apply for quick loans (100-10,000 KES)
- **Session Management**: Proper USSD session handling
- **Error Handling**: Comprehensive error handling and validation

## Project Structure

```
USSD/
├── ussd_service.py     # Main USSD service with FastAPI
├── config.py           # Configuration management
├── run.py              # Service runner script
├── test_ussd.py        # Test script for local testing
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
└── README.md           # This file
```

## Quick Start

### 1. Setup Environment

```bash
# Clone or navigate to the USSD folder
cd USSD

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env with your Africa's Talking credentials
# AT_API_KEY=your_actual_api_key_here
```

### 2. Run the Service

```bash
# Start the USSD service
python run.py

# Or run directly with uvicorn
uvicorn ussd_service:app --host 0.0.0.0 --port 5000 --reload
```

### 3. Test the Service

```bash
# Run tests
python test_ussd.py

# Or test manually with curl
curl -X POST "http://localhost:5000/ussd" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "sessionId=test123&serviceCode=*384*1#&phoneNumber=+254712345678&text="
```

## USSD Menu Structure

```
Welcome to HaliCred
1. Account Info
   └── Shows balance and status
   └── 0. Back
2. Send Money
   └── Enter recipient phone number
   └── Enter amount
   └── Confirmation
3. Check Credit Score
   └── Shows credit score and status
4. Loan Application
   └── 1. Quick Loan (Up to 10,000)
   └── 2. Personal Loan (Coming soon)
   └── 0. Back
5. Exit
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `AT_USERNAME` | Africa's Talking username | `sandbox` |
| `AT_API_KEY` | Africa's Talking API key | Required |
| `BACKEND_URL` | Backend API URL | `http://localhost:8000` |
| `USSD_HOST` | Service host | `0.0.0.0` |
| `USSD_PORT` | Service port | `5000` |
| `FLASK_ENV` | Environment mode | `development` |

### Africa's Talking Setup

1. Sign up at [Africa's Talking](https://africastalking.com/)
2. Get your API key from the dashboard
3. Set up a USSD code (e.g., `*384*1#`)
4. Configure callback URL: `http://your-domain:5000/ussd`

## API Endpoints

### POST /ussd
Main USSD callback endpoint that handles all USSD requests.

**Parameters:**
- `sessionId`: USSD session identifier
- `serviceCode`: USSD service code (e.g., *384*1#)
- `phoneNumber`: User's phone number
- `text`: User input text

**Response:** Plain text USSD response with CON/END prefix

### GET /health
Health check endpoint for monitoring service status.

**Response:** JSON with service status

## Development

### Running in Development Mode

```bash
# Set environment to development
export FLASK_ENV=development

# Run with auto-reload
python run.py
```

### Testing Different USSD Flows

```python
# Test data examples
test_cases = [
    {'text': ''},           # Main menu
    {'text': '1'},          # Account info
    {'text': '2'},          # Send money
    {'text': '2*254712345678'},  # Enter amount
    {'text': '2*254712345678*1000'},  # Complete transfer
    {'text': '4*1*5000'},   # Apply for 5000 KES loan
]
```

## Production Deployment

### Using Docker (Recommended)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "run.py"]
```

### Using systemd

```ini
[Unit]
Description=HaliCred USSD Service
After=network.target

[Service]
Type=simple
User=ussd
WorkingDirectory=/path/to/USSD
ExecStart=/usr/bin/python3 run.py
Restart=always

[Install]
WantedBy=multi-user.target
```

## Troubleshooting

### Common Issues

1. **Missing API Key Error**
   - Ensure `AT_API_KEY` is set in `.env` file
   - Check Africa's Talking dashboard for correct API key

2. **Connection Refused**
   - Verify service is running on correct host/port
   - Check firewall settings for port 5000

3. **USSD Not Working**
   - Verify callback URL is publicly accessible
   - Check Africa's Talking USSD code configuration
   - Review logs for error messages

### Logs

Service logs are output to console. For production, redirect to log files:

```bash
python run.py > ussd.log 2>&1
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support, contact:
- Email: support@halicred.com
- Phone: +254-XXX-XXXXXX
