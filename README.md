# 💬 SupportSense

### AI-Powered Customer Intent & Response Assistant

SupportSense is a small AI-powered customer support assistant built to apply concepts learned through an **AI Literacy** learning module.

It analyzes a customer's natural-language message and identifies the **intent, sentiment, recommended action, and an appropriate support response**. It also includes a **rule-based system** so that the behavior of traditional automation can be compared with AI-based interpretation.

---

## 🎯 Why I Built This

While learning about Artificial Intelligence, I realized that understanding concepts is only the first step.

The goal of SupportSense was to take concepts such as:

* Natural Language Processing (NLP)
* Pattern Recognition
* AI-based Decision Support
* Generative AI
* AI vs Rule-Based Automation
* Responsible AI

and apply them to a small, working application.

---

## 🚨 Problem

Customer support teams receive large numbers of messages written in many different ways.

For example:

> "Where is my package?"

> "My delivery is three days late."

> "The order still hasn't arrived."

Although these messages are phrased differently, they may represent the same underlying problem.

A support system therefore needs to understand the **meaning and context** of the message rather than simply matching a fixed keyword.

---

## 💡 Solution

SupportSense takes a customer message and performs four tasks:

```text
Customer Message
       ↓
Understand the message
       ↓
┌─────────────┬──────────────┬──────────────────┐
│    Intent   │  Sentiment   │ Recommended      │
│             │              │ Action           │
└─────────────┴──────────────┴──────────────────┘
                       ↓
              Generate Response
```

### Example

**Customer message**

> My laptop was supposed to arrive three days ago and I am really frustrated.

**SupportSense**

```text
Intent:              Delivery Issue
Sentiment:           Negative
Recommended Action:  Track Order
```

It also generates a suitable customer-support response.

---

## ✨ Features

### 1. Customer Intent Detection

SupportSense classifies messages into categories such as:

* Delivery Issue
* Refund Request
* Product Issue
* Payment Issue
* Order Cancellation
* General Inquiry

### 2. Sentiment Detection

The system identifies whether the message is:

* Positive
* Neutral
* Negative

### 3. Recommended Action

It suggests an appropriate next step, such as:

* Track Order
* Process Refund
* Contact Support
* Troubleshoot Product
* Cancel Order
* Provide Information

### 4. AI-Generated Response

Gemini generates a concise and polite response based on the customer's message.

### 5. Structured AI Output

The Gemini response is constrained using a defined schema so that the application receives predictable fields instead of arbitrary text.

### 6. AI vs Rule-Based Comparison

SupportSense contains two approaches:

**Rule-Based System**

Uses fixed keyword-based rules such as:

```text
IF message contains "refund"
→ Refund Request
```

**AI System**

Uses Gemini to interpret the overall meaning and context of the customer message.

This provides a practical demonstration of the difference between **rule-based automation and AI-based interpretation**.

### 7. Responsible AI Notice

The application reminds users that AI-generated responses may contain incorrect information and that human review is recommended for important decisions.

---

## 🧠 Concepts Applied

This project connects directly to concepts from my AI Literacy learning:

| Concept                         | How it is applied                                              |
| ------------------------------- | -------------------------------------------------------------- |
| **Artificial Intelligence**     | Uses Gemini to analyze and generate responses                  |
| **Natural Language Processing** | Understands natural-language customer messages                 |
| **Pattern Recognition**         | Identifies patterns in different customer queries              |
| **Decision Support**            | Recommends an appropriate action                               |
| **Generative AI**               | Generates customer-support responses                           |
| **AI vs Automation**            | Compares Gemini-based interpretation with fixed rules          |
| **Structured AI Output**        | Converts model output into a predictable application structure |
| **Responsible AI**              | Highlights the need for verification and human oversight       |

The project was inspired particularly by the customer-service example in the AI learning material, where language understanding, response selection, and sentiment/tone are used to improve customer interactions.

---

## 🏗️ Architecture

```text
                 Customer Message
                        │
                        ▼
                 Streamlit UI
                        │
                        ▼
              SupportSense Logic
                        │
              ┌─────────┴─────────┐
              │                   │
              ▼                   ▼
        Gemini AI Model      Rule-Based System
              │                   │
              │                   │
              ▼                   ▼
        Structured Result     Fixed-Rule Result
              │                   │
              └─────────┬─────────┘
                        ▼
                   Comparison
                        │
                        ▼
                  Display Results
```

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Google Gemini API**
* **Google GenAI Python SDK**
* **Pydantic**
* **python-dotenv**
* **Git & GitHub**

---

## 📂 Project Structure

```text
SupportSense/
│
├── app.py                 # Streamlit application
├── support_logic.py       # AI and rule-based logic
├── test_support.py        # Tests AI analysis
├── test_rules.py          # Tests rule-based analysis
├── test_gemini.py         # Tests Gemini API connection
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Files excluded from Git
└── .env                   # Local API key (not committed)
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/srichyavang-spec/SupportSense.git
cd SupportSense
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add your Gemini API key

Create a `.env` file:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Do **not** commit the `.env` file to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## 🧪 Example Inputs

Try messages such as:

### Delivery

```text
My package was supposed to arrive three days ago.
```

### Refund

```text
The headphones I received are damaged and I want my money back.
```

### Payment

```text
My card was charged twice for the same order.
```

### Cancellation

```text
I changed my mind and want to cancel my order.
```

### Positive Feedback

```text
My order arrived early. Excellent service!
```

---

## 🔍 What I Learned From Building It

The biggest takeaway from this project was that **AI literacy is more than knowing definitions**.

Building SupportSense helped me understand how concepts such as NLP, AI-generated content, decision support, and rule-based automation fit together inside an actual application.

It also reinforced an important lesson from responsible AI:

> AI output should not automatically be treated as correct.

The system therefore includes a reminder that generated responses should be reviewed, especially when decisions could have important consequences.

---

## ⚠️ Limitations

SupportSense is a learning project and is not intended to replace a production customer-support system.

Current limitations include:

* It does not connect to a real order database.
* Recommended actions are demonstrations rather than real transactions.
* AI-generated responses can still be incorrect.
* The rule-based system uses simple keyword matching.
* There is no persistent customer conversation history.

---

## 🔮 Future Improvements

Possible next steps include:

* Connect SupportSense to a mock order database.
* Add conversation history.
* Add confidence/uncertainty indicators.
* Expand intent categories.
* Add multilingual customer support.
* Add a feedback mechanism to evaluate AI responses.
* Add retrieval from a knowledge base.
* Deploy the application publicly.

---

## 📌 Learning Context

SupportSense was created as a practical application of concepts learned through an **AI Literacy module covering Exploring AI and Interacting with AI**.

The learning material introduced AI concepts including AI vs automation, machine learning, deep learning, NLP, different forms of AI, AI applications, AI roles, responsible AI, bias, hallucinations, and AI ethics.
The project was my attempt to move from **learning AI concepts to applying them**.

---

## 👨‍💻 Author

**Sri Chyavan Gorti**

B.Tech — Computer Science & Engineering (Artificial Intelligence)

---

⭐ If you found the project interesting, feel free to explore the repository and share your feedback.

