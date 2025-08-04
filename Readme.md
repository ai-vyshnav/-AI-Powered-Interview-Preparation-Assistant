git clone https://github.com/yourusername/prepmate.git
cd prepmate
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
GROQ_API_KEY=your_api_key_here
python app.py
prepmate/
├── app.py                # Main Flask application
├── interview_ai.py       # AI question and answer generation
├── requirements.txt      # Python dependencies
├── static/               # Static files (images, etc.)
│   ├── prepmate_logo.svg
│   └── prepmate_illustration.svg
├── templates/            # HTML templates
│   ├── home.html         # Home page
│   ├── interview_input.html  # Role input form
│   ├── results.html      # Questions and answers display
│   ├── interview.html    # Interview form
│   ├── feedback.html     # Feedback display
│   ├── result.html       # Simple results display
│   └── index_finall.html # Alternative modern homepage
└── README.md             # This file
Home Page: Navigate to the home page to learn about PrepMate's features

Input Role: Enter your target role or company

Generate Questions: Get customized interview questions

Practice: Review questions and sample answers

Record Answers: Optionally record your voice responses

Get Feedback: Submit your answers for analysis

Download: Save your interview materials for future reference