"""
Script to generate 100 questions, send them to the agent API endpoint,
and save the question-answer pairs in Hugging Face evaluation JSONL format.
"""

import json
import time
import requests
from typing import List, Dict
import os

# API endpoint
API_ENDPOINT = "https://ca-api-byaspw5k36op4.icywater-025b15d2.eastus2.azurecontainerapps.io/chat"

# Output file path
OUTPUT_FILE = "profile_data/evaluation_dataset.jsonl"

# 100 diverse questions about products the agent should be able to answer
QUESTIONS = [
    # Smart Eyewear questions
    "What are the main features of the SmartView Glasses?",
    "How do I sync my SmartView Glasses with my devices?",
    "What is the warranty period for SmartView Glasses?",
    "Can I return the SmartView Glasses if I don't like them?",
    "How do I clean and maintain my SmartView Glasses?",
    "Does the SmartView Glasses have UV protection?",
    "What is the battery life of the SmartView Glasses?",
    "How do I adjust the fit of my SmartView Glasses?",
    "What safety tips should I follow when using SmartView Glasses?",
    "How do I troubleshoot connection issues with SmartView Glasses?",
    
    # Camping gear questions
    "What's the best tent under $300 for two people?",
    "How do I set up the Alpine Explorer Tent?",
    "What weather protection features does the Alpine Explorer Tent have?",
    "What complete camping setup would you recommend under $500 for a family?",
    "Compare hiking boots from different brands - which offer the best value?",
    "What are the key features of the Alpine Explorer Tent?",
    "How many people can fit in the Alpine Explorer Tent?",
    "What materials is the Alpine Explorer Tent made of?",
    "Is the Alpine Explorer Tent waterproof?",
    "What accessories come with the Alpine Explorer Tent?",
    
    # Product comparison questions
    "Compare the features of SmartView Glasses and other smart eyewear products",
    "Which hiking boots offer the best durability for the price?",
    "What are the differences between various tent models?",
    "Which smart eyewear product has the best battery life?",
    "Compare the warranty policies of different products",
    
    # Product feature questions
    "What is augmented reality interface in SmartView Glasses?",
    "How does the voice-controlled AI assistant work in SmartView Glasses?",
    "Can the SmartView Glasses record HD video?",
    "Does SmartView Glasses have blue light filtering?",
    "How does wireless charging work for SmartView Glasses?",
    
    # Setup and usage questions
    "How do I get started with my new SmartView Glasses?",
    "What should I know about the break-in period for SmartView Glasses?",
    "How do I customize the augmented reality environment?",
    "What's the best way to set up a tent for camping?",
    "How do I choose the right hiking boots for my needs?",
    
    # Maintenance and care questions
    "How often should I clean my SmartView Glasses?",
    "What cleaning products are safe for SmartView Glasses?",
    "How do I store my camping gear properly?",
    "What's the best way to maintain hiking boots?",
    "How do I protect my tent from damage?",
    
    # Troubleshooting questions
    "My SmartView Glasses won't connect to my phone. What should I do?",
    "The battery on my SmartView Glasses drains quickly. How can I fix this?",
    "My tent poles are bent. Can I replace them?",
    "My hiking boots are uncomfortable. What can I do?",
    "The AR interface on my SmartView Glasses is glitchy. How do I fix it?",
    
    # Pricing and value questions
    "Is the SmartView Glasses worth the price?",
    "What's the best budget-friendly camping gear?",
    "Which products offer the best value for money?",
    "Are there any discounts available for bulk purchases?",
    "What's the return policy for camping gear?",
    
    # Safety and warranty questions
    "What safety features does the SmartView Glasses have?",
    "Is it safe to use SmartView Glasses while driving?",
    "What does the two-year warranty cover for SmartView Glasses?",
    "Are there any safety concerns with camping tents?",
    "What safety certifications do the products have?",
    
    # Technical specifications questions
    "What are the technical specifications of SmartView Glasses?",
    "What is the weight of the Alpine Explorer Tent?",
    "What materials are used in the hiking boots?",
    "What is the storage capacity of the SmartView Glasses?",
    "What are the dimensions of the Alpine Explorer Tent when packed?",
    
    # Customer support questions
    "How do I contact customer support for SmartView Glasses?",
    "What is the customer support email for Contoso Galaxy Innovations?",
    "How long does it take to get a response from customer support?",
    "What information do I need when contacting customer support?",
    "Is there a live chat option for customer support?",
    
    # Additional product questions
    "What other products does Contoso Galaxy Innovations offer?",
    "Are there any upcoming product releases?",
    "Can I get replacement parts for my products?",
    "Where can I buy these products?",
    "Do you offer international shipping?",
    
    # Usage scenarios questions
    "Can I use SmartView Glasses for outdoor activities?",
    "Is the Alpine Explorer Tent suitable for winter camping?",
    "Are the hiking boots good for rocky terrain?",
    "Can I use SmartView Glasses for work presentations?",
    "Is the camping gear suitable for beginners?",
    
    # Compatibility questions
    "What devices are compatible with SmartView Glasses?",
    "Can I use SmartView Glasses with iOS and Android?",
    "Are the camping tents compatible with standard tent accessories?",
    "Do the hiking boots work with different types of socks?",
    "Can I use third-party accessories with these products?",
    
    # More specific questions
    "What is the return policy timeframe for all products?",
    "How do I track my order status?",
    "What payment methods do you accept?",
    "Do you offer gift cards?",
    "Can I get a refund if I'm not satisfied with my purchase?",
    
    # Final questions to reach 100
    "What makes Contoso Galaxy Innovations products unique?",
    "How do I register my product for warranty?",
    "What should I do if my product arrives damaged?",
    "Can I exchange my product for a different model?",
    "How long does shipping typically take?",
    "Do you offer product demonstrations?",
    "What is the most popular product you sell?",
    "Are there any customer reviews I can read?",
    "How do I leave a product review?",
    "Do you have a loyalty program?",
]


def send_question_to_api(question: str) -> str:
    """
    Send a question to the API endpoint and return the response.
    
    Args:
        question: The question to send to the API
        
    Returns:
        The response text from the API
    """
    headers = {
        "Content-Type": "application/json",
    }
    
    payload = {
        "message": question
    }
    
    try:
        response = requests.post(API_ENDPOINT, json=payload, headers=headers, stream=True)
        response.raise_for_status()
        
        # Read the streaming response
        full_response = ""
        for line in response.iter_lines():
            if line:
                line = line.decode('utf-8')
                if line.startswith('data: '):
                    data = json.loads(line[6:])
                    if data.get('type') == 'message':
                        full_response += data.get('content', '')
                    elif data.get('type') == 'completed_message':
                        full_response += data.get('content', '')
        
        return full_response.strip()
    
    except requests.exceptions.RequestException as e:
        print(f"Error sending question '{question}': {e}")
        return f"Error: {str(e)}"


def save_to_jsonl(question_answer_pairs: List[Dict[str, str]], output_file: str):
    """
    Save question-answer pairs to a JSONL file in Hugging Face evaluation format.
    
    Args:
        question_answer_pairs: List of dictionaries with 'question' and 'answer' keys
        output_file: Path to the output JSONL file
    """
    # Ensure the directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for pair in question_answer_pairs:
            f.write(json.dumps(pair, ensure_ascii=False) + '\n')
    
    print(f"Saved {len(question_answer_pairs)} question-answer pairs to {output_file}")


def main():
    """
    Main function to generate questions, send them to the API, and save results.
    """
    print(f"Starting evaluation dataset generation...")
    print(f"API Endpoint: {API_ENDPOINT}")
    print(f"Output File: {OUTPUT_FILE}")
    print(f"Number of questions: {len(QUESTIONS)}")
    print("-" * 80)
    
    question_answer_pairs = []
    
    for i, question in enumerate(QUESTIONS, 1):
        print(f"[{i}/{len(QUESTIONS)}] Processing: {question[:60]}...")
        
        # Send question to API
        answer = send_question_to_api(question)
        
        # Store the pair
        question_answer_pairs.append({
            "question": question,
            "answer": answer
        })
        
        # Small delay to avoid overwhelming the API
        time.sleep(0.5)
        
        print(f"  ✓ Answer received (length: {len(answer)} chars)")
    
    # Save to JSONL file
    save_to_jsonl(question_answer_pairs, OUTPUT_FILE)
    
    print("-" * 80)
    print("✓ Evaluation dataset generation complete!")
    print(f"✓ Total pairs saved: {len(question_answer_pairs)}")
    print(f"✓ File location: {os.path.abspath(OUTPUT_FILE)}")


if __name__ == "__main__":
    main()