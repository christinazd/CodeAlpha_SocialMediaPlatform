# Mini Social Media Platform

A simplified Instagram/Twitter-style web app built with **Django** (Python) and **HTML/CSS/Vanilla JavaScript**, using SQLite.

## Tech Stack

- **Backend:** Django 4.2
- **Frontend:** HTML, CSS, Vanilla JS
- **Database:** SQLite
- **UI palette:** [#005461](https://colorhunt.co/palette/00546101879000b7b5f4f4f4), #018790, #00B7B5, #F4F4F4

## Features

- **User profiles** – profile picture, username, bio, followers/following counts, list of posts
- **Posts** – create (text + optional image), view feed, delete own posts
- **Comments** – comment on posts, view under each post
- **Likes** – like/unlike posts (no duplicates), AJAX updates
- **Follow** – follow/unfollow users

## How to Run

1. **Create and activate virtual environment** (if not already done):
   ```bash
   py -m venv venv
   .\venv\Scripts\Activate.ps1   # Windows PowerShell
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations** (if needed):
   ```bash
   python manage.py migrate
   ```

4. **Start the server:**
   ```bash
   python manage.py runserver
   ```

5. **Open in browser:**  
   **http://127.0.0.1:8000/**

## How to Use

- **Register** – http://127.0.0.1:8000/register/
- **Login** – http://127.0.0.1:8000/login/
- **Feed** – http://127.0.0.1:8000/ (all posts)
- **Profile** – Navbar → Profile (or `/profile/<username>/`)
- **Create post** – Navbar → Create Post
- **Logout** – Navbar → Logout

From the feed or a profile you can like posts (heart button), comment, and follow/unfollow users. You can edit your profile (including profile picture) from your own profile page.

## Project Structure

- `social_platform/` – Django project settings and root URLs
- `users/` – User model (extended), auth, profiles
- `posts/` – Post model, feed, create, delete
- `social/` – Follow model, follow toggle, like toggle
- `comments/` – Comment model, create comment
- `templates/` – Base and app templates
- `static/css/` – Styles (color palette applied)
- `media/` – User-uploaded images (created on first upload)
