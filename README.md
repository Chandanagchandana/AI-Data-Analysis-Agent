
# 🤖 AI-Powered Data Analysis Agent

An interactive AI-powered data analysis application that helps users upload sales datasets, explore business information, generate visualizations, and ask questions using Google Gemini AI.

## 🚀 Project Overview

The AI Data Analysis Agent combines Python-based data analysis with Generative AI to simplify the process of understanding business data.

Users can upload CSV files, view important sales metrics, explore interactive charts, and ask questions in natural language. The AI agent uses predefined Python tools to analyze the dataset and provide relevant insights.

## ✨ Features

- CSV dataset upload
- Dataset preview and information
- CSV validation and error handling
- Total revenue calculation
- Total quantity sold
- Average order value calculation
- Best-selling product identification
- Product-wise revenue analysis
- Region-wise revenue analysis
- Missing value and duplicate record detection
- Interactive Plotly visualizations
- Monthly sales trend analysis
- AI-powered natural language question answering
- LangChain tool-calling agent
- Dark-themed Streamlit dashboard


## 📸 Project Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard.png)

### Sales Data Visualizations
![Sales Visualizations](screenshots/visualizations.png)

### AI Data Analysis Agent
![AI Agent](screenshots/ai-agent.png)


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Dashboard development |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Google Gemini AI | AI-powered responses |
| LangChain | AI agent and tool calling |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
AI-Data-Analysis-Agent/
│
├── app.py
├── ai_agent.py
├── data_analysis.py
├── visualizations.py
├── sales_data.csv
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 📸 Project Screenshots

### Dashboard Overview
![Dashboard](screenshots/dashboard.png)

### Sales Visualizations
![Visualizations](screenshots/visualizations.png)

### AI Data Analysis Agent
![AI Agent](screenshots/ai-agent.png)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI-Data-Analysis-Agent
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. The user uploads a CSV sales dataset.
2. The application validates the uploaded data.
3. Pandas processes the dataset and calculates sales metrics.
4. Plotly generates interactive charts.
5. The user enters a question in the AI assistant.
6. Gemini AI determines which available analysis tool is relevant.
7. LangChain connects the AI model with predefined Python tools.
8. The selected tool calculates the required information.
9. The AI agent returns a natural-language response.

## 📊 Sample Analysis

The application can answer questions such as:

- What is the total revenue?
- Which product generated the highest revenue?
- Which region performed best?
- What are the monthly sales trends?
- Which product sold the highest quantity?

## 🔮 Future Enhancements

- Excel file upload support
- More dataset categories
- Advanced statistical analysis
- Automated data cleaning
- More AI-powered insights
- Deployment to Streamlit Community Cloud

## 👩‍💻 Developer

**Chandana G.**

Computer Science and Engineering Graduate | 2026

Interested in Software Development, Python, Data Analytics and Generative AI.
