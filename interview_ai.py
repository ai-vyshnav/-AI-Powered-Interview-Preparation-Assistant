import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_questions(role):
    prompt = f"Generate 10 detailed interview questions for the role of {role}. Include a mix of technical questions specific to the role and behavioral questions. Format each question with a number followed by the question text. Each question must be on a new line."
    
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": "You are an expert HR preparing interview questions. Create detailed, challenging questions that test both technical knowledge and soft skills. Format each question on a separate line with a number prefix (1., 2., etc.)."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=800,
        temperature=0.7
    )
    
    questions = response.choices[0].message.content
    formatted_questions = [q.strip() for q in questions.split('\n') if q.strip()]
    return formatted_questions

def generate_answers(role, questions):
    """Generate sample answers for the interview questions"""
    questions_text = "\n".join(questions)
    prompt = f"For the role of {role}, provide comprehensive sample answers to these interview questions:\n\n{questions_text}\n\nProvide detailed, professional answers that demonstrate the skills and knowledge expected for this role."
    
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": "You are an expert career coach providing sample answers to interview questions. Create detailed, professional responses that showcase relevant skills, experience, and knowledge. Each answer should be comprehensive and demonstrate best practices for interview responses."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=1500,
        temperature=0.7
    )
    
    answers = response.choices[0].message.content
    formatted_answers = [a.strip() for a in answers.split('\n\n') if a.strip()]
    return formatted_answers

def generate_questions_and_answers(role):
    """Generate both questions and answers for a role"""
    questions = generate_questions(role)
    answers = generate_answers(role, questions)
    return questions, answers
