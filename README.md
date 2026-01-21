# Sports Match Management Web Application

## Overview

This is the **Capstone project for CS50’s Web Programming with Python and JavaScript**, where I had to create a full-stack web application that could manage information about all sports, for instance matches, results, and leaderboards in an organized and interactive way.

The back end of the application is implemented using **Django**, whereby the database models, authentication, routing, and server-side logic are taken care of. **HTML, CSS, and JavaScript** are used for the frontend to have a dynamic and user-friendly interface. The project goal is to demonstrate capability in designing and implementing a complete web application by combining Python and JavaScript adhering to the concepts that cover the coursework. It has **mobile-responsive** frontend to make the entire site work well on phones, tablets, and desktops.

The application is designed in such a way that **requires user registration** to start using core functionalities such as **creating matches, updating scores, updating a profile, and logging out**. These features are restricted for use only by **registered users**, on the other hand **unregistered visiting users** can only view the leaderboard and home page. After registration, the user can **add matches in different categories such as Football, Basketball, Cricket** or choose **Other** from the drop-down selection menu to create a match for sports like **Tennis, Chess**, and many more. **Only the user who has created a match will update the score, and other users can only view the scores.** Once the score is updated, the system automatically finds the **result**, which shows whether **Team A has won, Team B has won**, or there is a **TIE**.

The application also has a **leaderboard section** where all the categories of sports are displayed, and the teams properly ranked. The leaderboard is automatically updatable; it has been demonstrated in JavaScript. In addition, users have the right to set or change their profile information, **i.e. profile picture, username, and email.** The same has been applied for **unique usernames and emails constraints** to avoid repetition. This structure guarantees that only **registered users can access core functionalities like creating matches, updating scores, and managing profiles of users,** whereas visitors will still be able to **explore its results and leaderboards without registering**.

The **motivation** behind the project was the observation that fast and centralized access to sports information is critical for those who actively follow several sports. Rather than having different portals opened for different games, this particular application gives a unified system wherein a user can view the match results and leaderboards of different categories of sports. The project offers an optimal solution to sports enthusiasts who desire to stay apace with minimal effort by combining  match creation, automatic result calculation, and dynamically updated leaderboards.

## Distinctiveness and Complexity

This project is very fundamentally different in purpose and even implementation from any other assignment that I had worked on in the course of CS50 Web Programming. The other projects varied all the way from static pages, simple CRUD operations, social-style interactions, and many more while this one is quite different, with a focus on sports match management: a complex data model, controlled permissions by the user, and processing the outcomes automatically. This is going to introduce a rule-based system where the matches, teams, scores, and outcomes are all tied together, creating a higher demand for coordination between back-end logic and front behavior.

It uses Django to develop a full-stack web solution, not like the **Project 0 - Search**, which was created using merely static HTML and CSS. In particular, core functionalities will rely on server-side logic, database interactions for storage, and user authentication. This goes beyond a static search interface in scale.

Compared to **Project 1 - Wiki**, which covered rather plain content creation and editing without many relations between the elements, this project is based on several various Django models that try to mimic real-life sports structures. So, only the match creator will be allowed to update a score, hence enforcing the ownership rule that has been missing from the past work.

While the **Project 2 - Commerce** project had a couple of them, its focus is really on the behavior of a marketplace: listings, bidding, and transactions. This project, however, is very rich in the domain-specific logic around scoring sports, automatic determination of results, and leaderboards based on categories. The real challenge is to compute outcomes and rankings, not really on running commercial workflows.

Contrast with **Project 3 - Mail**, which was focused on frontend JavaScript and asynchronous communication; this one is more about the backend architecture and data integrity. JavaScript is used selectively, particularly for incremental interactivity like leaderboards that change without refreshing, but the logic behind those is still mainly server-based.

Comparatively, this project targeted more toward purpose rather than social interaction, like in **Project 4 - Network**, where it was more to do with social interactions such as posting, liking, and following users. This application is for a non-social purpose. Users do not interact with wide-open content feeds or social relationships, but only on properly structured permissions with structured match data. Interaction is via structured match data and clearly defined permissions, making the project quite different from a social networking platform.

This project prominently required the detailed design and implementation of several related Django models, including authentication and authorization. Role-based access control was used for safeguarding operations of updating scores—only the creators of matches. Also, the application automates the calculation of results of a match when users submit scores, and it automatically updates the team standings displayed in the leaderboard. Mobile responsiveness to make the interface work on every device was an integration where JavaScript came in. In general, these seem to be far more sophisticated than any one project that came across at the beginning of the series in terms of complexity and depth.

## File Structure and Documentation

### Root Directory

- `manage.py`  
  One of Django management commands with an ability to perform several administrative tasks.

- `db.sqlite3`  
  SQLite database that stores the following information: users, matches, scores, as well as leaderboard data.

- `requirements.txt`  
  It showcases all Python packages needed to bring this project to life, among which are Django and Pillow.

- `README.md`  
  Documentation of the project.

### Application `sports/`

- `models.py`
  This contains models for users, matches, and teams. It contains logic for showing relationships between models and how the results are determined.

- `views.py`  
  This is where the view logic for the application is implemented. It contains logic to create a new match, update the score, list the leaderboard, login, and update profiles basically every functionality of the application is implemented in this .py file.

- `urls.py`  
  This file maps the URLs to the respective views within the sports application.

- `admin.py`  
  The admin interface of Django is helped by registering all the models.

### Templates (`sports/templates/sports/`)

- `access_denied.html`  
  This is a page that is specially designed for unregistered users who tries to access into the application without registering and displays the message of **You must be logged in to access this feature.**.

- `create_match.html`  
  Specific page designed for **users** that are registered, to create a match for their specific category.

- `edit_match.html`  
  The main motive of this html file/page is to display all the matches that is created by registered users and navigate to **update_score.html** page to let **only** specific users who has created the match to update the scores.

- `index.html`  
  This is a home site giving general information and navigation.

- `layout.html`  
  Displays the content of sidebar **Match List, Leaderboard, Update My Matches, Update Profile, Logout**. It is a re-useable html page that is applied in every page of this project expect **Login and Register**. This html file navigates to correct urls for Update my Matches, **Update Profile and Logout** if users are logged-in to the system and if they are not logged-in they it directs to **access_denied.html** page. Where as, **Match List and Leaderboard** are universal page users can watch the content of these page either they are registered/logged-in or not.

- `leaderboard.html`  
  Displays dynamically ranked teams.

- `login.html`  
  Displays the login page of the application.

- `register.html`  
  Displays the registration page of the application.

- `update_score.html`  
  The main motive of this html file/page is to simply allows the **users to update the scores of the matches which they have created**.

- `update_profile.html`  
  This is where users can update their profile information.

### Static Files (`sports/static/sports/`)

- 'css/'

  Contains all styling files that have a `.css` extension.

- `js/stats.js`  
  The leaderboard is dynamically updated in the background based on the data observed.

- `fonts/`  
  Consists of the Poppins font, used throughout the application.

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
