# 🤖 CODSOFT AI Chatbot — Task 1

A Python-based **Rule-Based AI Chatbot** developed as part of the CODSOFT Artificial Intelligence Internship.

The chatbot uses predefined rules, conditional statements and regular expression pattern matching to understand user inputs and generate appropriate responses. It features an interactive web interface built using Streamlit.

## 📌 Project Overview

This project demonstrates the fundamentals of Natural Language Processing (NLP), pattern matching and conversational flow through a simple rule-based chatbot.

Users can interact with the chatbot through a web interface and ask questions related to programming, Artificial Intelligence, general knowledge, entertainment and more.

## ✨ Features

- **Rule-Based Conversation:** Uses predefined rules and regular expressions to identify user intents.
- **Personalized Interaction:** Recognizes and remembers the user's name during the current session.
- **General Conversation:** Responds to greetings, thanks and common conversational questions.
- **AI & Technology Knowledge:** Answers basic questions about Python, AI, Machine Learning, Deep Learning, NLP and Robotics.
- **Entertainment:** Provides jokes, fun facts, movie recommendations and simple stories.
- **Basic Calculator:** Performs arithmetic operations such as addition, subtraction, multiplication and division.
- **Unit Conversion:** Supports kilometres to metres conversion.
- **Date & Time:** Displays the current system date and time.
- **Interactive Interface:** Built using Streamlit with a dark-themed UI.
- **Chat History:** Maintains conversation history during the current session.
- **Suggested Questions:** Provides quick questions to help users interact with the chatbot.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Regular Expressions (re) | Pattern matching and intent recognition |
| Datetime | Date and time functionality |
| Operator | Arithmetic calculations |

## 📂 Project Structure

```text
CODSOFT_TASK1_Chatbot/
│
├── app.py              # Streamlit web application
├── chatbot.py          # Chatbot logic and response handling
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── .gitignore          # Files excluded from Git
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tanishqbhorpe/CODSOFT_TASK1_Chatbot.git
```

### 2. Navigate to the project directory

```bash
cd CODSOFT_TASK1_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 💬 Example Interactions

| User Input | Chatbot Response |
|---|---|
| Hello | Greeting message |
| What is Python? | Explanation of Python |
| What is AI? | Explanation of Artificial Intelligence |
| What is Machine Learning? | Explanation of Machine Learning |
| Tell me a joke | Displays a predefined joke |
| What is 25 + 35? | The answer is 60 |
| Convert 100 kilometres to metres | 100 kilometres = 100000 metres |
| What is my name? | Returns the saved session name |

## 🧠 How It Works

1. The user enters a message through the Streamlit interface.
2. The input is converted into lowercase and normalized.
3. Regular expressions identify predefined keywords and patterns.
4. Conditional statements determine the matching intent.
5. The chatbot generates a predefined response.
6. The conversation is stored in Streamlit session state and displayed in the interface.

**Note:** This project uses a rule-based approach. It does not use a trained Machine Learning model or an external Large Language Model.

## 🚧 Current Limitations

- Responses are limited to predefined rules and patterns.
- It cannot understand every possible natural-language question.
- User names are stored only for the current session.
- It does not learn automatically from conversations.
- Calculations and conversions support a limited set of operations.

## 🔮 Future Improvements

- Expand the intent recognition system.
- Add more conversational patterns and knowledge categories.
- Integrate an NLP-based intent classification model.
- Add persistent user profiles using a database.
- Support additional mathematical operations and unit conversions.

## 👨‍💻 Developer

**Tanishq Bhorpe**

B.Tech – Artificial Intelligence and Machine Learning

PES Modern College of Engineering, Pune

- GitHub: https://github.com/tanishqbhorpe
- LinkedIn: https://www.linkedin.com/in/tanishq-bhorpe-985382339

## 🎓 Internship Details

**Organization:** CODSOFT  
**Domain:** Artificial Intelligence  
**Task:** Task 1 – Rule-Based Chatbot  
**Internship Duration:** 15 December 2026 – 15 January 2027

---

⭐ If you find this project interesting, feel free to explore the repository!

**#CODSOFT #ArtificialIntelligence #Python #Streamlit #Chatbot #NLP #Internship**
