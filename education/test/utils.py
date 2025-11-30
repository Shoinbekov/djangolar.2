from django.contrib.auth.models import User
from rest_framework.test import APIClient


def create_user(username="user1", password="pass1234"):
    user = User.objects.create_user(username=username, password=password)
    return user


def auth_client(user):
    client = APIClient()
    resp = client.post("/api/token/", {
        "username": user.username,
        "password": "pass1234",
    })
    token = resp.data["access"]
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return client
