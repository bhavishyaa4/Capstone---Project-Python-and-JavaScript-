# Sports Match Management Web Application

## Overview

This is the **Capstone project for CS50’s Web Programming with Python and JavaScript**, where I had to create a full-stack web application that could manage information about all sports, for instance matches, results, and leaderboards in an organized and interactive way.

The back end of the application is implemented using **Django**, whereby the database models, authentication, routing, and server-side logic are taken care of. **HTML, CSS, and JavaScript** are used for the frontend to have a dynamic and user-friendly interface. The project goal is to demonstrate capability in designing and implementing a complete web application by combining Python and JavaScript adhering to the concepts that cover the coursework. It has **mobile-responsive** frontend to make the entire site work well on phones, tablets, and desktops.

The application is designed in such a way that **requires user registration** to start using core functionalities such as **creating matches, updating scores, updating a profile, and logging out**. These features are restricted for use only by **registered users**, on the other hand **unregistered visiting users** can only view the leaderboard and home page. After registration, the user can **add matches in different categories such as Football, Basket Ball, Cricket** or choose **Other** from the drop-down selection menu to create a match for sports like **Tennis, Chess**, and many more. **Only the user who has created a match will update the score, and other users can only view the scores.** Once the score is updated, the system automatically finds the **result**, which shows whether **Team A has won, Team B has won**, or there is a **TIE**.

The application also has a **leaderboard section** where all the categories of sports are displayed, and the teams properly ranked. The leaderboard is automatically updatable; it has been demonstrated in JavaScript. In addition, users have the right to set or change their profile information, **i.e. profile picture, username, and email.** The same has been applied for **unique usernames and emails constraints** to avoid repetition. 

This structure guarantees that only **registered users can access core functionalities like creating matches, updating scores, and managing profiles of users,** whereas visitors will still be able to **explore its results and leaderboards without registering.** as Underline what it has primarily been designed to do.

## Distinctiveness and Complexity

This project is evidently distinct from all other projects done so far in the course. Unlike the social network in project 4, the users cannot follow one another, make posts, like and share their contents, or have created intersubjective social life. It is not that this application does not revolve around the social interaction of users, but rather that it is about management over structured data sets of sports.

It is also not an e-commerce application, like project 2. This project does not offer features for making purchases and selling products, shopping carts, orders, or payment processing. Instead, it does the core functionality around sports matches management, score recording, and leaderboard computation—all idle in a completely different problem domain. 

The project's complexity exceeds that of the other class projects done previously. There are several Django models set up, relationships established, and database migrations defined to see the evolution of a model—it has views protected with authentication and media handling. The front end is well structured across multiple pages and has one-page custom styling. JavaScript has been used for the purpose of better user interactivity. The designing of this system itself required very careful planning of the database structure, access control, and application flow, thereby making this task far more challenging than what had been dealt with earlier in the course.

## File Structure and Contents

- `manage.py` – Django management script used to run the server and perform administrative tasks.
- `capstone/` – Main Django project directory containing settings, URLs, and configuration files.
- `sports/` – Main Django application for the project.
  - `models.py` – Defines database models for sports, matches, users, and related data.
  - `views.py` – Contains application logic and request handling.
  - `urls.py` – URL routing specific to the sports app.
  - `admin.py` – Registers models for Django’s admin interface.
  - `migrations/` – Database migration files showing model evolution.
- `static/sports/` – Static frontend assets such as CSS, Fonts, JavaScript files.
- `media/profile_pics` – Directory for uploaded media files.
- `requirements.txt` – Lists Python dependencies required to run the application.
- `README.md` – Project documentation.

## How to Run the Application

1. **Clone the repository** to your local machine.
2. **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On macOS/Linux
    source venv/bin/activate
    # On Windows
    .\venv\Scripts\activate
    ```
3. **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4. **Make migrations and migrate the database:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```
5. **Create a superuser** to access the Django admin interface:
    ```bash
    python manage.py createsuperuser
    ```
6. **Start the development server:**
    ```bash
    python manage.py runserver
    ```

## Additional Information

For image uploads, the project depends on Pillow, which is a Python Imaging Library. Pillow has been majorly used in handling **user profile images** for uploading, resizing, and managing profile pictures to keep those uniform within the application.

The frontend uses the **Poppins**, stored in the `static/sports/fonts/` directory. I liked this font because it has a clean and modern look that feels both professional and contemporary when applied to this application. It's the same reason I have used Poppins site-wide in the application so that it looks good at every part of the interface.


