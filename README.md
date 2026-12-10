# 🛡️ SpamGuard AI – Intelligent Spam Message Detector

SpamGuard AI is a machine-learning-powered web application that identifies whether a text message is **Spam** or **Ham (Legitimate)**.

Built with Python, Streamlit, and Scikit-learn, the application uses the Naive Bayes algorithm to analyze messages and estimate the probability that a message is spam.

## ✨ Features

- 🤖 **Machine Learning:** Uses the Multinomial Naive Bayes classification algorithm.
- 📝 **Message Detection:** Accepts text messages for spam detection.
- 📊 **Probability Estimation:** Displays the estimated spam probability.
- ⚡ **Instant Prediction:** Analyzes messages and returns results.
- 🖥️ **Interactive Interface:** Built using Streamlit.
- 🔍 **Text Processing:** Uses CountVectorizer to transform messages into numerical features.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning |
| CountVectorizer | Text feature extraction |
| MultinomialNB | Spam classification |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
SpamGuard-AI/
│
├── app.py
├── spam_model.py
├── requirements.txt
└── README.md
```

### File Descriptions

- `app.py`: Creates the Streamlit user interface and displays prediction results.
- `spam_model.py`: Contains the training messages, machine-learning pipeline, and prediction function.
- `requirements.txt`: Lists the Python dependencies.
- `README.md`: Provides project documentation.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SpamGuard-AI.git
```

### 2. Navigate into the project folder

```bash
cd SpamGuard-AI
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

SpamGuard AI follows a machine-learning pipeline:

1. **Data Collection:** Uses labeled examples of spam and legitimate messages.
2. **Text Vectorization:** CountVectorizer converts text messages into numerical features.
3. **Model Training:** Multinomial Naive Bayes learns patterns from the labeled messages.
4. **Prediction:** The trained model classifies new messages as spam or ham.
5. **Probability Estimation:** The application calculates the estimated probability of a message belonging to the spam category.

## 🔬 Machine Learning Algorithm

The project uses **Multinomial Naive Bayes**, a probabilistic classification algorithm commonly used for text classification.

The model is implemented using Scikit-learn's `make_pipeline()` function, combining CountVectorizer and MultinomialNB.

## 🚀 Future Improvements

- Expand the training dataset with real-world examples.
- Improve model accuracy through evaluation and testing.
- Add message history.
- Improve the user interface and animations.
- Add support for different languages.
- Deploy the application online.

## ⚠️ Current Limitations

This is an educational machine-learning prototype trained on a small sample dataset. Its predictions are not guaranteed to be accurate for all real-world messages. A larger, representative dataset and proper model evaluation are needed before practical deployment.

## 👩‍💻 Author

**Yayneabeba Emshaw**

Software Engineering Student | Aspiring AI Engineer

## 📄 License

This project is currently available for educational and learning purposes.
