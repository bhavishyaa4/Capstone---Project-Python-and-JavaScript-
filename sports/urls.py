from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('access-denied/', views.access_denied, name='access_denied'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.create_match, name='create_match'),
    path('update-profile/', views.update_profile, name='update_profile'),
    path('edit-match', views.edit_score, name='edit_match'),
    path('delete-match/<int:match_id>/', views.delete_match, name='delete_match'),
    path('update-score/<int:match_id>/', views.update_score, name='update_score'),
    path('api/stats/', views.stats_api, name='stats_api'),
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),
]
