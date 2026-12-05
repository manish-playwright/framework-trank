# test_socialmedia.py

from pages.socialmedia import socialmedia

def test_socialmedia(page):

    about_obj = socialmedia(page)

    about_obj.socialmediapageclick()