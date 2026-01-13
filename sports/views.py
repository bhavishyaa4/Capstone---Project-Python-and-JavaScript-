from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from collections import defaultdict
from .models import Match
import re

def index(request):
    matches = Match.objects.all().order_by('sport', '-match_date')
    return render(request, 'sports/index.html', {
        "matches": matches
    })

def access_denied(request):
    return render(request, "sports/access_denied.html", {
        "message": "You must log in or register to use this feature."
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            return render(request, "sports/login.html", {
                "message": "Username and password are required."
            })

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")
        else:
            return render(request, "sports/login.html", {
                "message": "Invalid username or password."
            })

    return render(request, "sports/login.html")

def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirmation = request.POST.get("confirmation", "")

        if not username:
            return render(request, "sports/register.html", {
                "message": "Username cannot be empty."
            })

        if User.objects.filter(username=username).exists():
            return render(request, "sports/register.html", {
                "message": "Username already exists."
            })

        if not re.match(r"^[a-zA-Z0-9_]+$", username):
            return render(request, "sports/register.html", {
                "message": "Username can only contain letters, numbers, and underscores."
            })

        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_regex, email):
            return render(request, "sports/register.html", {
                "message": "Invalid email address."
            })

        if User.objects.filter(email=email).exists():
            return render(request, "sports/register.html", {
                "message": "Email already registered."
            })

        if len(password) < 6:
            return render(request, "sports/register.html", {
                "message": "Password must be at least 6 characters long."
            })

        if password != confirmation:
            return render(request, "sports/register.html", {
                "message": "Passwords do not match."
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        profile_pic = request.FILES.get("profile_picture")
        if profile_pic:
            user.profile.profile_picture = profile_pic
            user.profile.save()

        user.save()

        login(request, user)
        return redirect("/login/?registered=1")

    return render(request, "sports/register.html")

@login_required
def create_match(request):
    if request.method == 'POST':
        sport = request.POST.get('sport', '').strip()
        custom_sport = request.POST.get('custom_sport', '').strip()
        team_a = request.POST.get('team_a', '').strip()
        team_b = request.POST.get('team_b', '').strip()
        match_date = request.POST.get('match_date', '').strip()

        if not sport or not team_a or not team_b or not match_date:
            return render(request, 'sports/create_match.html', {
                'message': 'All fields except custom sport are required.'
            })
        
        if sport == 'Other' and not custom_sport:
            return render(request, 'sports/create_match.html', {
                'message': 'Please specify the custom sport.'
            })

        Match.objects.create(
            user=request.user,
            sport=sport,
            custom_sport=custom_sport if sport == 'Other' else '',
            team_a=team_a,
            team_b=team_b,
            match_date=match_date
        )

        return redirect('index')

    return render(request, 'sports/create_match.html')

@login_required
def update_score(request, match_id):
    match = get_object_or_404(Match, pk=match_id)

    if request.user != match.user:
        return redirect('access_denied')

    if request.method == "POST":
        score_a = request.POST.get("score_a", "").strip()
        score_b = request.POST.get("score_b", "").strip()

        match.score_a_text = score_a if score_a else "N/A"
        match.score_b_text = score_b if score_b else "N/A"
        match.save()

        return redirect('index')

    return render(request, "sports/update_score.html", {"match": match})

@login_required
def update_profile(request):
    user = request.user

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()

        if not username:
            return render(request, "sports/update_profile.html", {"message": "Username cannot be empty.", "user": user})

        if User.objects.filter(username=username).exclude(id=user.id).exists():
            return render(request, "sports/update_profile.html", {"message": "Username already exists.", "user": user})

        if not re.match(r"^[a-zA-Z0-9_]+$", username):
            return render(request, "sports/update_profile.html", {"message": "Username can only contain letters, numbers, and underscores.", "user": user})

        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_regex, email):
            return render(request, "sports/update_profile.html", {"message": "Invalid email address.", "user": user})

        if User.objects.filter(email=email).exclude(id=user.id).exists():
            return render(request, "sports/update_profile.html", {"message": "Email already in use.", "user": user})

        user.username = username
        user.email = email
        user.save()

        profile_pic = request.FILES.get("profile_picture")
        if profile_pic:
            user.profile.profile_picture = profile_pic
            user.profile.save()

        return render(request, "sports/update_profile.html", {"message": "Profile updated successfully!", "user": user})

    return render(request, "sports/update_profile.html", {"user": user})
 
def parse_score(score_text, sport):
    if not score_text:
        return None 

    try:
        if sport == "Cricket":
            return int(score_text.split("/")[0])

        if "-" in score_text:
            return int(score_text.split("-")[0])

        if ":" in score_text:
            return int(score_text.split(":")[0])

        return int(score_text)
    except:
        return None

def stats_api(request):
    matches = Match.objects.all()
    data = {}

    for match in matches:
        score_a = parse_score(match.score_a_text, match.sport)
        score_b = parse_score(match.score_b_text, match.sport)

        if score_a is None or score_b is None:
            continue

        sport_name = match.sport if match.sport != "Other" else match.custom_sport

        for team, score, opp_score in [
            (match.team_a, score_a, score_b),
            (match.team_b, score_b, score_a)
        ]:
            data.setdefault(sport_name, {})
            data[sport_name].setdefault(team, {
                "matches": 0,
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "points": 0,
                "win_loss_ratio": 0
            })

            stats = data[sport_name][team]
            stats["matches"] += 1

            if score > opp_score:
                stats["wins"] += 1
                stats["points"] += 3
            elif score == opp_score:
                stats["draws"] += 1
                stats["points"] += 1
            else:
                stats["losses"] += 1

            stats["win_loss_ratio"] = (
                stats["wins"] / stats["losses"]
                if stats["losses"] > 0
                else stats["wins"]
            )

    return JsonResponse(data)


def leaderboard_view(request):
    return render(request, "sports/leaderboard.html")

@login_required
def edit_score(request):
    user_matches = Match.objects.filter(user=request.user).order_by('sport', 'custom_sport', '-match_date')
    return render(request, "sports/edit_match.html", {"matches": user_matches})

@login_required
def delete_match(request, match_id):
    match = get_object_or_404(Match, id=match_id, user=request.user)
    match.delete()
    return redirect('edit_match')

@login_required
def logout_view(request):
    logout(request)
    request.session.flush()

    return redirect('login')