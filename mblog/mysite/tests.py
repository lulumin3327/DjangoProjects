
from django.test import TestCase
from django.urls import reverse
from django.db import IntegrityError, transaction

from .models import Post
from .templatetags.markdown_extras import render_markdown


class BlogTests(TestCase):

    def setUp(self):
        self.post = Post.objects.create(
            title="測試文章",
            slug="test-post",
            body="這是一篇測試文章。",
        )

    # 測試 1：首頁是否正常開啟
    def test_homepage_status_code(self):
        response = self.client.get(reverse("mysite:index"))
        self.assertEqual(response.status_code, 200)

    # 測試 2：沒有文章時是否顯示提示
    def test_homepage_empty_state(self):
        Post.objects.all().delete()

        response = self.client.get(reverse("mysite:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "目前還沒有文章")

    # 測試 3：文章詳細頁是否正常開啟
    def test_post_detail_status_code(self):
        response = self.client.get(
            reverse("mysite:post-detail", args=[self.post.slug])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.post.title)

    # 測試 4：不存在的文章是否回傳 404
    def test_post_detail_not_found(self):
        response = self.client.get(
            reverse("mysite:post-detail", args=["not-found"])
        )

        self.assertEqual(response.status_code, 404)

    # 測試 5：Slug 是否不允許重複
    def test_slug_must_be_unique(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Post.objects.create(
                    title="另一篇文章",
                    slug="test-post",
                    body="重複的 Slug",
                )

    # 測試 6：Markdown 是否能正確轉換
    def test_markdown_rendering(self):
        result = render_markdown("這是 **粗體文字**")

        self.assertIn("<strong>粗體文字</strong>", result)

    # 測試 7：XSS 是否受到防護
    def test_markdown_xss_protection(self):
        malicious_content = (
            "<script>alert('XSS')</script>\n\n"
            "<img src=x onerror=alert(1)>"
        )

        result = render_markdown(malicious_content)

        self.assertNotIn("<script", result.lower())
        self.assertNotIn("</script>", result.lower())
        self.assertNotIn("onerror", result.lower())
