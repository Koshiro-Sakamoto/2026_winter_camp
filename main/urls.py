from django.urls import path

from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("post/", views.post_form, name="post_form"),
    path("account/<int:user_id>/", views.account, name="account"),
    path("chat/", views.chat_list, name="chat_list"),
    path("chat/<int:user_id>/", views.chat_room, name="chat_room"),
]