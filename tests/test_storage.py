from app.storage import default_storage


def test_storage_save_and_list():
    default_storage.clear()
    pid = default_storage.save_post({"title": "x", "content": "y", "author": "z"})
    posts = default_storage.list_posts()
    assert any(p["id"] == pid for p in posts)
