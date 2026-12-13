# Mergington High School Activities API

A FastAPI application that allows students to view extracurricular activities and teachers to manage registrations.

## Features

- View all available extracurricular activities
- View current participants
- Teacher-only registration and unregister actions
- Hashed teacher credentials and signed teacher sessions

## Getting Started

1. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Create a teacher account (the password is prompted securely and stored as a hash):

   ```
   cd src
   python create_teacher.py teacher-name
   ```

3. Set a persistent session signing key and run the application:

   ```
   export AUTH_SECRET_KEY="a-long-random-secret"
   uvicorn app:app --app-dir src --reload
   ```

   Set `COOKIE_SECURE=true` when serving over HTTPS. The local `src/teachers.json` file is ignored by Git.

4. Open http://localhost:8000. Students can view activities and participants; teachers sign in to manage registrations.

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| GET    | `/auth/status`                                                    | Check whether the current browser is signed in as a teacher         |
| POST   | `/auth/login`                                                     | Sign in with a teacher username and password                         |
| POST   | `/auth/logout`                                                    | Sign out the current browser                                         |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Register a student (teacher sign-in required)                        |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student (teacher sign-in required)                    |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
