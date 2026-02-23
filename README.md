# Guess the Place

A full-stack web application built with Django where users can upload images of locations and challenge others to guess the exact place. 

## Features
* **Custom User Authentication:** Secure sign-up, login, and customized user profiles extending the default Django User model.
* **Image Handling:** Seamless media uploading and serving.
* **Victory Condition Engine:** A custom backend algorithm that sanitizes string inputs (handling whitespace and case-sensitivity) to perfectly evaluate exact-match guesses.
* **Post-Locking Mechanism:** The first user to guess correctly wins; the backend then secures the post, locking out further guesses and displaying a dynamic victory banner.
* **Polished UI/UX:** Fully responsive, modern feed design utilizing Bootstrap 5 and custom CSS.

## Tech Stack
* **Backend:** Python, Django
* **Database:** MySQL
* **Frontend:** HTML5, CSS3, Bootstrap 5

## Local Setup Instructions
If you wish to run this project locally:
1. Clone the repository.
2. Install dependencies: `pip install django mysqlclient pillow python-dotenv`
3. Create a MySQL database named `guess_the_place`.
4. Create a `.env` file in the root directory and add your DB credentials.
5. Run migrations: `python manage.py migrate`
6. Start the server: `python manage.py runserver`