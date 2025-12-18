import unittest

from app import create_app
from app.extensions import db
from app.posts.models import Post


class PostsCrudTestCase(unittest.TestCase):
    def setUp(self):

        self.app = create_app("testing")
        self.client = self.app.test_client()


        with self.app.app_context():
            db.create_all()

    def tearDown(self):

        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_get_posts_list_empty(self):
        resp = self.client.get("/post")
        self.assertEqual(resp.status_code, 200)


    def test_create_post_success(self):
        resp = self.client.post(
            "/post/create",
            data={"title": "Test title", "content": "Test content long enough"},
            follow_redirects=True
        )
        self.assertEqual(resp.status_code, 200)

        with self.app.app_context():
            post = Post.query.first()
            self.assertIsNotNone(post)
            self.assertEqual(post.title, "Test title")

    def test_create_post_validation_error(self):

        resp = self.client.post(
            "/post/create",
            data={"title": "", "content": ""},
            follow_redirects=True
        )
        self.assertEqual(resp.status_code, 200)

        with self.app.app_context():
            self.assertEqual(Post.query.count(), 0)

    def test_post_detail_404(self):
        resp = self.client.get("/post/999999")
        self.assertEqual(resp.status_code, 404)

    def test_update_post_success(self):
        with self.app.app_context():
            post = Post(title="Old", content="Old content long enough")
            db.session.add(post)
            db.session.commit()
            post_id = post.id

        resp = self.client.post(
            f"/post/{post_id}/update",
            data={"title": "New", "content": "New content long enough"},
            follow_redirects=True
        )
        self.assertEqual(resp.status_code, 200)

        with self.app.app_context():
            updated = db.get_or_404(Post, post_id)
            self.assertEqual(updated.title, "New")

    def test_delete_post_success(self):
        with self.app.app_context():
            post = Post(title="To delete", content="Content long enough")
            db.session.add(post)
            db.session.commit()
            post_id = post.id

        resp = self.client.post(
            f"/post/{post_id}/delete",
            follow_redirects=True
        )
        self.assertEqual(resp.status_code, 200)

        with self.app.app_context():
            self.assertEqual(Post.query.count(), 0)


if __name__ == "__main__":
    unittest.main()
