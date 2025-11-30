import pytest
from education.models import Course, Lesson
from education.tests.utils import create_user, auth_client


@pytest.mark.django_db
def test_lesson_create_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="Test", owner=user)

    resp = client.post("/api/v1/education/lessons/", {
        "course_id": c.id,
        "title": "L1",
        "content": "123",
    })

    assert resp.status_code == 201
    assert Lesson.objects.count() == 1


@pytest.mark.django_db
def test_lesson_create_bad_not_owner():
    owner = create_user("owner")
    other = create_user("other")
    client = auth_client(other)
    c = Course.objects.create(title="Test", owner=owner)

    resp = client.post("/api/v1/education/lessons/", {
        "course_id": c.id,
        "title": "L1",
        "content": "123",
    })

    assert resp.status_code == 403


@pytest.mark.django_db
def test_lesson_delete_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="C", owner=user)
    l = Lesson.objects.create(course=c, title="L", content="X")

    resp = client.delete(f"/api/v1/education/lessons/{l.id}/")
    assert resp.status_code == 204
    l.refresh_from_db()
    assert l.deleted_at is not None


@pytest.mark.django_db
def test_lesson_publish_unpublish():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="C", owner=user)
    l = Lesson.objects.create(course=c, title="L", content="X")

    resp = client.post(f"/api/v1/education/lessons/{l.id}/publish/")
    assert resp.status_code == 200
    l.refresh_from_db()
    assert l.is_published is True

    resp = client.post(f"/api/v1/education/lessons/{l.id}/unpublish/")
    assert resp.status_code == 200
    l.refresh_from_db()
    assert l.is_published is False


@pytest.mark.django_db
def test_lesson_move_good():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="C", owner=user)

    l1 = Lesson.objects.create(course=c, title="A", content="x", order=1)
    l2 = Lesson.objects.create(course=c, title="B", content="y", order=2)

    resp = client.put(
        f"/api/v1/education/lessons/{l2.id}/move/",
        {"before_lesson_id": l1.id},
        format="json",
    )
    assert resp.status_code == 200
    l2.refresh_from_db()
    assert l2.order < l1.order


@pytest.mark.django_db
def test_lesson_move_bad_wrong_before_id():
    user = create_user()
    client = auth_client(user)
    c = Course.objects.create(title="C", owner=user)
    l = Lesson.objects.create(course=c, title="A", content="x")

    resp = client.put(
        f"/api/v1/education/lessons/{l.id}/move/",
        {"before_lesson_id": 999},
        format="json",
    )
    assert resp.status_code == 404
