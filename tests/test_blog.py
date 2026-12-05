# test_blog.py

from pages.blog import blog

def test_blog(page):

    blog_obj = blog(page)

    blog_obj.blog_options_clicking()