import pytest
from django.urls import reverse
from education.models import Course
from education.tests.utils import create_user, auth_client


@pytest.mark.django_db
def test_course_create_good():
    user = create_user()
    client = auth_client(user)

    data = {"title": "Test course", "description": "Desc"}
    resp = client.post("/api/v1/education/courses/", data)

    assert resp.status_code == 201
    assert resp.data["title"] == "Test course"
    assert Course.objects.count() == 1


@pytest.mark.django_db
def test_course_create_bad_missing_title():
    user = create_user()
    client = auth_client(user)

    resp = client.post("/api/v1/education/courses/", {"description": "no title"})
    assert resp.status_code == 400


@pytest.mark.django_db
def test_course_list():
    user = create_user()
    client = auth_client(user)

    Course.objects.create(title="A", owner=user)
    Course.objects.create(title="B", owner=user)

    resp = client.get("/api/v1/education/courses/")
    assert resp.status_code == 200
    assert len(resp.data) == 2


@pytest.mark.django_db
def test_course_retrieve_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="A", owner=user)

    resp = client.get(f"/api/v1/education/courses/{c.id}/")
    assert resp.status_code == 200
    assert resp.data["title"] == "A"


@pytest.mark.django_db
def test_course_retrieve_bad():
    user = create_user()
    client = auth_client(user)

    resp = client.get("/api/v1/education/courses/999/")
    assert resp.status_code == 404


@pytest.mark.django_db
def test_course_update_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="Old", owner=user)

    resp = client.put(
        f"/api/v1/education/courses/{c.id}/",
        {"title": "New", "description": "desc", "is_active": True},
        format="json",
    )
    assert resp.status_code == 200
    assert resp.data["title"] == "New"


@pytest.mark.django_db
def test_course_update_not_owner():
    owner = create_user("owner")
    other = create_user("other")
    client = auth_client(other)
    c = Course.objects.create(title="Old", owner=owner)

    resp = client.put(
        f"/api/v1/education/courses/{c.id}/",
        {"title": "New", "description": "desc", "is_active": True},
        format="json",
    )
    assert resp.status_code == 403


@pytest.mark.django_db
def test_course_delete_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="Course", owner=user)

    resp = client.delete(f"/api/v1/education/courses/{c.id}/")
    assert resp.status_code == 204
    c.refresh_from_db()
    assert c.deleted_at is not None


@pytest.mark.django_db
def test_course_activate_deactivate():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="Course", owner=user, is_active=False)

    resp = client.post(f"/api/v1/education/courses/{c.id}/activate/")
    assert resp.status_code == 200
    c.refresh_from_db()
    assert c.is_active is True

    resp = client.post(f"/api/v1/education/courses/{c.id}/deactivate/")
    assert resp.status_code == 200
    c.refresh_from_db()
    assert c.is_active is False
