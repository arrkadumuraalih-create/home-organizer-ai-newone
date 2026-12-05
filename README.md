# 🏠 Home Organize AI – Smart Home Organization System

## 1. Project Title

**Home Organize AI – AI-Based Smart Home Organization and Management System**

## 2. Project Description

Home Organize AI is an AI-integrated web application that helps users organize their homes efficiently. It uses Google Gemini AI to generate personalized home organization plans based on room details and user requirements.

The application provides organization ideas, storage suggestions, cleaning tips, step-by-step action plans, and budget-friendly recommendations. It also uses Supabase to store generated plans so users can view their previous organization history.

## 3. Problem Statement

Managing and organizing household spaces can be difficult because people may not know how to arrange their belongings, use available storage efficiently, or maintain a clean and organized environment.

Traditional organization methods require manual planning and effort.

Home Organize AI addresses this problem by providing personalized, AI-generated organization suggestions based on the user's needs.

## 4. Objectives

- Develop an AI-powered home organization application.
- Generate personalized organization suggestions.
- Provide useful storage and cleaning recommendations.
- Reduce manual planning effort.
- Store generated plans in a cloud database.
- Allow users to view and delete previous plans.
- Provide a simple and user-friendly interface.

## 5. Project Features

- **AI-Based Suggestions:** Generates personalized home organization plans using Google Gemini AI.
- **Room Selection:** Allows users to select the room they want to organize.
- **Custom Requirements:** Accepts specific user requirements.
- **Storage Suggestions:** Provides suitable storage and arrangement ideas.
- **Cleaning Tips:** Generates useful cleaning recommendations.
- **Step-by-Step Planning:** Provides an organized action plan.
- **Budget-Friendly Ideas:** Suggests affordable organization methods.
- **Plan History:** Displays previously generated plans.
- **Delete Plans:** Allows users to delete saved plans.
- **Cloud Database:** Stores organization plans using Supabase.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| Google Gemini API | AI-based plan generation |
| Supabase | Cloud database |
| PostgreSQL | Database management system |
| Git and GitHub | Version control and source code hosting |
| Render | Web application deployment |

## 7. Frontend Architecture and Technologies

The frontend provides an interface through which users interact with the application.

**Technologies:**
- HTML5
- CSS3
- JavaScript
- Jinja2 templates provided by Flask

**Frontend Components:**
- Home page with room selection.
- User requirements input form.
- Result page displaying AI-generated suggestions.
- History page displaying saved organization plans.
- Delete option for saved plans.
- Dashboard template for the application interface.

The frontend communicates with the Flask backend through form submissions and HTTP requests.

## 8. Backend Architecture and Technologies

The backend is developed using Python Flask.

**Main backend responsibilities:**
- Receive room details and user requirements.
- Validate form inputs.
- Send prompts to Google Gemini AI.
- Receive AI-generated suggestions.
- Save generated plans to Supabase.
- Retrieve previous plans.
- Delete selected plans.

**Main backend files:**

- `app.py` – Flask application and route management.
- `ai_service.py` – Gemini AI integration and plan generation.
- `database.py` – Supabase database operations.

## 9. Supabase Database Integration

The application uses Supabase, a cloud database platform based on PostgreSQL.

Supabase is integrated with Python using the Supabase Python client.

**Database operations:**
- Insert generated organization plans.
- Retrieve saved plans.
- Display plan history.
- Delete selected plans.

Database credentials are stored securely in environment variables and are not included in the GitHub repository.

## 10. Database Schema / Tables

**Table Name: `home_plans`**

| Column Name | Data Type | Description |
|---|---|---|
| id | int8 | Unique plan identifier |
| room_name | text | Name of the selected room |
| requirements | text | User's organization requirements |
| ai_suggestions | text | AI-generated organization plan |
| created_at | timestamptz | Date and time the plan was created |

**Database:** PostgreSQL  
**Platform:** Supabase

## 11. Authentication and Authorization

The current version does not implement user login, registration, or role-based authorization.

The application uses environment variables to protect API and database credentials. Database access is performed through the Flask backend.

Authentication and user-specific access control are planned as future enhancements.

## 12. API Endpoints and Documentation

The Flask application provides the following routes:

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Displays the home page |
| `/generate` | POST | Generates an AI organization plan and saves it |
| `/history` | GET | Displays previously saved plans |
| `/delete/<plan_id>` | POST | Deletes a selected plan |

**API Workflow:**

1. User enters room details and requirements.
2. Flask receives the submitted form.
3. Gemini AI generates an organization plan.
4. Flask sends the generated plan to Supabase.
5. The result page displays the generated suggestions.

These endpoints are implemented as Flask application routes. A separate REST API specification is not currently provided.

## 13. AI Integration Details

**AI Service:** Google Gemini API  
**Python Library:** Google Gen AI SDK

The project integrates Google Gemini AI to generate personalized home organization plans.

**How AI integration works:**

1. The user selects a room.
2. The user enters organization requirements.
3. The Flask backend sends a structured prompt to Gemini.
4. Gemini processes the prompt.
5. The AI generates personalized suggestions.
6. The generated response is displayed on the result page.
7. The plan is stored in Supabase.

**AI-generated output includes:**
- Organization ideas.
- Storage suggestions.
- Cleaning tips.
- Step-by-step action plans.
- Budget-friendly suggestions.

The AI model is configured in `ai_service.py`.

## 14. Project Folder Structure

```text
Home-Organize-AI/
│
├── app.py
├── ai_service.py
├── database.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── history.html
│   └── dashboard.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── test_ai.py
├── test_database.py
└── check_key.py
```

**Folder explanation:**

- `templates/` – Contains HTML frontend pages.
- `static/` – Contains CSS stylesheets and JavaScript files.
- `app.py` – Main Flask application.
- `ai_service.py` – Google Gemini AI integration.
- `database.py` – Supabase database connection and operations.
- `requirements.txt` – Python dependencies.
- `.env` – Local environment variables; not uploaded to GitHub.
- `.gitignore` – Excludes sensitive and unnecessary files.
- `test_ai.py` – AI integration testing.
- `test_database.py` – Database integration testing.
- `check_key.py` – Temporary API key checking utility.

## 15. Installation and Setup Instructions

**Prerequisites:**
- Python 3.10 or later.
- Visual Studio Code.
- Git.
- Google Gemini API key.
- Supabase account.

**Step 1: Clone the repository**

```bash
git clone https://github.com/arrkadumuraalih-create/home-organizer-ai-newone.git
```

**Step 2: Open the project folder**

```bash
cd home-organizer-ai-newone
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the virtual environment (Windows)**

```powershell
venv\Scripts\activate
```

**Step 5: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Configure environment variables**

Create a `.env` file in the project root directory and add the required credentials.

**Step 7: Run the application**

```bash
python app.py
```

**Step 8: Open the application**

Visit:

```text
http://127.0.0.1:5000
```

## 16. Environment Variables Configuration

The project requires the following environment variables:

```env
GEMINI_API_KEY=your_gemini_api_key
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_secret_key
```

**Important:**
- Replace placeholder values with your own credentials.
- Never upload the `.env` file to GitHub.
- Configure the same variables in the Render dashboard when deploying.

## 17. Application Screenshots

Add screenshots of your actual running application in this section.

**Home Page**

![Home Page](<img width="1258" height="768" alt="image" src="https://github.com/user-attachments/assets/0c777158-7931-418c-bf12-2fe0d7ae0af6" />
)

**AI Generated Organization Plan**

![AI Result Page](<img width="805" height="895" alt="image" src="https://github.com/user-attachments/assets/055a4e30-cbf9-49bb-921a-f1f66283b5fb" />
)

**Saved Plans / History**

![History Page](https://home-organizer-ai-newone.onrender.com/history)


## 18. Deployment Details

The application is deployed using Render.

**Deployment Configuration:**

| Setting | Value |
|---|---|
| Hosting Platform | Render |
| Runtime | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Source Code | GitHub |

**GitHub Repository:**

https://github.com/arrkadumuraalih-create/home-organizer-ai-newone

**Live Application URL:**

https://home-organizer-ai-newone.onrender.com/

## 19. Future Enhancements

- User registration and login.
- User-specific organization history.
- Image-based room analysis.
- AI-powered room design recommendations.
- Furniture arrangement suggestions.
- Budget estimation for home organization.
- Multilingual support.
- Downloadable organization plans.
- Improved dashboard and analytics.

## 20. References and Documentation

- Python: https://www.python.org/
- Flask: https://flask.palletsprojects.com/
- Google Gemini API: https://ai.google.dev/gemini-api/docs
- Google Gen AI SDK: https://googleapis.github.io/python-genai/
- Supabase: https://supabase.com/docs
- PostgreSQL: https://www.postgresql.org/docs/
- HTML: https://developer.mozilla.org/en-US/docs/Web/HTML
- CSS: https://developer.mozilla.org/en-US/docs/Web/CSS
- JavaScript: https://developer.mozilla.org/en-US/docs/Web/JavaScript
- Render: https://render.com/docs
- GitHub: https://docs.github.com/

---

**Project Name:** Home Organize AI

**Project Type:** AI Integration-Based Web Application

**Developed Using:** Python Flask, Google Gemini AI, and Supabase

**Repository:** https://github.com/arrkadumuraalih-create/home-organizer-ai-newone
