
import markdown
import nh3

from django import template
from django.utils.safestring import mark_safe

register = template.Library()


# 允許 Markdown 產生的 HTML 標籤
ALLOWED_TAGS = {
    "h1", "h2", "h3", "h4", "h5", "h6",
    "p", "br", "hr",
    "strong", "em", "del",
    "ul", "ol", "li",
    "blockquote",
    "a", "img",
    "code", "pre",
    "table", "thead", "tbody",
    "tr", "th", "td",
}

# 允許特定標籤使用的屬性
ALLOWED_ATTRIBUTES = {
    "a": {"href", "title"},
    "img": {"src", "alt", "title", "width", "height"},
    "code": {"class"},
    "pre": {"class"},
    "th": {"align"},
    "td": {"align"},
}


@register.filter(name="render_markdown")
def render_markdown(value):
    if not value:
        return ""

    # 將 Markdown 轉換成 HTML
    html = markdown.markdown(
        value,
        extensions=["fenced_code"],
    )

    # 清除不安全的 HTML
    clean_html = nh3.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes={"http", "https", "mailto"},
    )

    # 清理完成後才標記為安全 HTML
    return mark_safe(clean_html)
