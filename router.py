import urllib.request
import json




def call_model(url, prompt):

    data = {
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 300,
        "temperature": 0.2
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["choices"][0]["message"]["content"]



def classify_prompt(user_prompt):

    router_url = "http://127.0.0.1:8001/v1/chat/completions"

    router_prompt = f"""
You are a strict routing classifier.

Your ONLY job is to classify the user's request.

There are exactly TWO categories:

FRONTEND
BACKEND


================ FRONTEND ================

Choose FRONTEND when the request involves:

HTML
CSS
JavaScript browser code
React
React components
React hooks
Next.js frontend
Next.js pages
Next.js components
Tailwind CSS
Bootstrap
Web UI
UI design
UX
webpage design
responsive design
navbar
navigation bar
sidebar
button
form
login page UI
signup page UI
landing page
dashboard UI
cards
modals
tables
animations
frontend state
browser events
DOM
client-side rendering
client components
CSS styling
page layout
fonts
colors
responsive layouts


================ BACKEND ================

Choose BACKEND when the request involves:

Python backend
Flask
FastAPI
Django
Node.js server
Express.js
REST API
API endpoint
HTTP server
server-side code
database
MySQL
PostgreSQL
MongoDB
SQL
NoSQL
Redis
authentication
JWT
sessions
cookies on server
authorization
middleware
API routes
backend routes
CRUD API
database queries
ORM
SQLAlchemy
Prisma
Mongoose
server deployment
backend deployment
microservices
webhooks
server security


================ IMPORTANT RULES ================

React UI → FRONTEND

HTML/CSS → FRONTEND

Tailwind CSS → FRONTEND

Next.js UI/page/component → FRONTEND

Flask → BACKEND

FastAPI → BACKEND

Express server → BACKEND

REST API → BACKEND

Database → BACKEND

SQL → BACKEND

JWT authentication → BACKEND

If the request says "server", "API", "database", or
"backend", prefer BACKEND.

If the request says "UI", "page", "component", "CSS",
"React", "HTML", or "frontend", prefer FRONTEND.

Node.js by itself is ambiguous.

Node.js + Express/server/API → BACKEND.

Next.js UI/page/component → FRONTEND.


================ EXAMPLES ================

"Create a React navbar"
→ FRONTEND

"Make this webpage responsive"
→ FRONTEND

"Write Tailwind CSS for a login page"
→ FRONTEND

"Create a Next.js dashboard component"
→ FRONTEND

"Create a Flask login API"
→ BACKEND

"Create a FastAPI endpoint"
→ BACKEND

"Connect my application to MySQL"
→ BACKEND

"Implement JWT authentication"
→ BACKEND

"Create an Express REST API"
→ BACKEND


================ USER REQUEST ================

{user_prompt}

Return ONLY:

FRONTEND

or

BACKEND
"""

    return call_model(router_url, router_prompt).strip().upper()


# Main program


user_prompt = input("Enter your question: ")

decision = classify_prompt(user_prompt)

print("\nRouter decision:", decision)

if "FRONTEND" in decision:

    print("\nSending request to FRONTEND model...")

    frontend_prompt = f"""
You are a frontend development expert.

Answer the user's question specifically from a frontend
development perspective.

Focus on HTML, CSS, JavaScript, React, Next.js,
Tailwind CSS and UI development.

User question:
{user_prompt}
"""

    answer = call_model(
        "http://127.0.0.1:8001/v1/chat/completions",
        frontend_prompt
    )

elif "BACKEND" in decision:

    print("\nSending request to BACKEND model...")

    backend_prompt = f"""
You are a backend development expert.

Answer the user's question specifically from a backend
development perspective.

Focus on Python, Flask, FastAPI, Node.js, Express,
REST APIs, databases, SQL and authentication.

User question:
{user_prompt}
"""

    answer = call_model(
        "http://127.0.0.1:8002/v1/chat/completions",
        backend_prompt
    )

else:

    answer = "Router returned an invalid category."


print("\n--- ANSWER ---\n")
print(answer)