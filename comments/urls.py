from django.urls import path
from . import views

app_name = 'comments'

urlpatterns = [
    path('post/<int:post_id>/comment/', views.create_comment_view, name='create_comment'),
]
