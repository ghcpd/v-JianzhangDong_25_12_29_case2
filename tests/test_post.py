from app import post


def test_create_post_permission():
    post._posts.clear()
    res = post.create_post("t", "c", "USER")
    assert res["status"] == "error"
    res = post.create_post("t", "c", "ADMIN")
    assert res["status"] == "ok"
    assert len(post.list_posts()) == 1
