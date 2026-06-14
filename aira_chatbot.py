# ==========================================
# AIRA - AI & ML Learning Assistant
# Internship Project 1
# Developed by: Arya Makwana
# ==========================================

print("=" * 55)
print("🤖 Welcome to AIRA")
print("📚 AI & ML Learning Assistant")
print("Type 'help' to see all commands")
print("Type 'exit' to quit")
print("=" * 55)

while True:

    user = input("\nYou: ").strip().lower()

    # Exit
    if user in ["exit", "quit", "bye"]:
        print("\nAIRA: Goodbye! Keep learning AI & ML. 🚀")
        break

    # Greetings
    elif user in ["hi", "hello", "hey"]:
        print("AIRA: Hello! Nice to meet you. 😊")

    # Help Menu
    elif user == "help":
        print("\n========== AIRA COMMANDS ==========")
        print("hi / hello")
        print("what is ai")
        print("applications of ai")
        print("what is machine learning")
        print("types of machine learning")
        print("what is deep learning")
        print("what is data science")
        print("python")
        print("sql")
        print("career")
        print("resume")
        print("linkedin")
        print("projects")
        print("quiz")
        print("creator")
        print("motivate me")
        print("exit")
        print("===================================")

    # AI
    elif user == "what is ai":
        print("AIRA: AI stands for Artificial Intelligence.")
        print("AIRA: It enables machines to perform tasks that normally require human intelligence.")

    elif user == "applications of ai":
        print("AIRA: Popular AI Applications:")
        print("- Chatbots")
        print("- Virtual Assistants")
        print("- Healthcare")
        print("- Self-driving Cars")
        print("- Recommendation Systems")

    # Machine Learning
    elif user == "what is machine learning":
        print("AIRA: Machine Learning is a subset of AI.")
        print("AIRA: It allows computers to learn from data.")

    elif user == "types of machine learning":
        print("AIRA: Main Types of Machine Learning:")
        print("1. Supervised Learning")
        print("2. Unsupervised Learning")
        print("3. Reinforcement Learning")

    # Deep Learning
    elif user == "what is deep learning":
        print("AIRA: Deep Learning is a subset of Machine Learning.")
        print("AIRA: It uses neural networks with multiple layers.")

    # Data Science
    elif user == "what is data science":
        print("AIRA: Data Science involves collecting,")
        print("analyzing, and interpreting data to gain insights.")

    # Python
    elif user == "python":
        print("AIRA: Python is one of the most popular")
        print("programming languages for AI and ML.")

    # SQL
    elif user == "sql":
        print("AIRA: SQL stands for Structured Query Language.")
        print("AIRA: It is used to manage databases.")

    # Career
    elif user == "career":
        print("AIRA: Career Options in AI & ML:")
        print("- AI Engineer")
        print("- Machine Learning Engineer")
        print("- Data Scientist")
        print("- Data Analyst")
        print("- AI Researcher")

    # Resume
    elif user == "resume":
        print("AIRA: Resume Tips:")
        print("- Add Projects")
        print("- Mention Internships")
        print("- Include Certifications")
        print("- Highlight Technical Skills")

    # LinkedIn
    elif user == "linkedin":
        print("AIRA: LinkedIn Tips:")
        print("- Upload a professional photo")
        print("- Add certifications")
        print("- Share project updates")
        print("- Connect with professionals")

    # Projects
    elif user == "projects":
        print("AIRA: Beginner AI/ML Projects:")
        print("- AI Chatbot")
        print("- Spam Detector")
        print("- Movie Recommender")
        print("- Study Planner")
        print("- Student Assistant")

    # Quiz
    elif user == "quiz":

        score = 0

        print("\n🎯 AIRA AI & ML QUIZ")
        print("----------------------")

        q1 = input("Q1. What does AI stand for? ").lower()

        if "artificial intelligence" in q1:
            print("✅ Correct")
            score += 1
        else:
            print("❌ Correct Answer: Artificial Intelligence")

        q2 = input("Q2. Which language is most used in AI? ").lower()

        if q2 == "python":
            print("✅ Correct")
            score += 1
        else:
            print("❌ Correct Answer: Python")

        q3 = input("Q3. ML is a subset of AI? (yes/no) ").lower()

        if q3 == "yes":
            print("✅ Correct")
            score += 1
        else:
            print("❌ Correct Answer: Yes")

        q4 = input("Q4. SQL is used for databases? (yes/no) ").lower()

        if q4 == "yes":
            print("✅ Correct")
            score += 1
        else:
            print("❌ Correct Answer: Yes")

        q5 = input("Q5. Deep Learning uses Neural Networks? (yes/no) ").lower()

        if q5 == "yes":
            print("✅ Correct")
            score += 1
        else:
            print("❌ Correct Answer: Yes")

        print("\n======================")
        print("Quiz Completed!")
        print("Your Score:", score, "/ 5")

        if score == 5:
            print("🏆 Excellent!")
        elif score >= 3:
            print("👍 Good Job!")
        else:
            print("📚 Keep Learning!")

        print("======================")

    # Motivation
    elif user == "motivate me":
        print("AIRA: Success comes from consistent practice.")
        print("AIRA: Keep learning and keep building projects! 🚀")

    # Creator
    elif user == "creator":
        print("AIRA: I am AIRA (AI & ML Learning Assistant).")
        print("AIRA: Created by Arya Makwana.")

    # Fallback
    else:
        print("AIRA: Sorry, I don't understand that command.")
        print("AIRA: Type 'help' to see available commands.")