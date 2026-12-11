# Healthcare Chatbot

An AI-powered healthcare chatbot developed using Python that provides general healthcare information and conversational assistance.

## Features

- Interactive chatbot interface.
- AI-powered conversational responses.
- Provides general healthcare information.
- Offers possible causes of common health concerns.
- Secure API key management using environment variables.
- Exception handling for API errors.
- Continuous conversation through a command-line interface.

## Technologies Used

- Python
- AI API Integration
- python-dotenv

## Project Structure

```text
Healthcare-Chatbot/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Healthcare-Chatbot
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project directory.

5. Add your API key:

   ```env
   GEMINI_API_KEY=your_api_key
   ```

6. Run the application:

   ```bash
   python main.py
   ```

## Usage

- Run the Python application.
- Enter your healthcare-related questions.
- Type `exit` to close the chatbot.

## Disclaimer

This chatbot provides general health information and is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.