# Fake News Headline Generator in Python
import random
import sys

# Ensure UTF-8 output encoding for Windows terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

subjects = [
    "Prime Minister Modi",
    "Virat Kohli", 
    "Shahrukh Khan", 
    "Saif Ali Khan",
    "Salman Khan"
]

actions = [
    "is going to launch a space startup",
    "is planning a surprise dance performance",
    "is opening a luxury street tea stall",
    "is starting a secret celebrity cooking show",
    "is training for a marathon"
]

places = [
    "in Mumbai",
    "in Delhi",
    "in Bengaluru",
    "in Hyderabad",
    "in London"
]

def generate_headline():
    """Generates a random humorous fake news headline."""
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)
    return f"{subject} {action} {place}"

def main():
    print("==================================================")
    print("    FAKE NEWS HEADLINE GENERATOR (Python)")
    print("==================================================")
    
    while True:
        headline = generate_headline()
        print(f"\n[Generated Headline]\n=> {headline}")

        user_input = input("\nPress Enter to generate another headline (type 'no' to quit): ").strip().lower()
        if user_input in ["no", "n", "exit", "quit"]:
            print("\nThank you for using Fake News Headline Generator. Goodbye!\n")
            break

if __name__ == "__main__":
    main()
