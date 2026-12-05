
import pytest

from pages.technologies import technologies

@pytest.mark.smoke
def test_ecomdev (page):
    ecomdev_obj = technologies(page)
    ecomdev_obj.ecomdev_options_clicking()

@pytest.mark.smoke
def test_MobAppDev (page):
    MobAppDev_obj = technologies(page)
    MobAppDev_obj.MobAppDev_options_clicking()

      