

import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading (page):
    trading_obj = verticals(page)
    trading_obj.trading_options_clicking()

@pytest.mark.smoke
def test_retail_ecommerce (page):
    retail_ecommerce_obj = verticals(page)
    retail_ecommerce_obj.retail_options_clicking()

@pytest.mark.smoke
def test_healthcare (page):
    healthcare_obj = verticals(page)
    healthcare_obj.healthcare_options_clicking()    

@pytest.mark.smoke
def test_fintech (page):
    fintech_obj = verticals(page)
    fintech_obj.fintech_options_clicking()

@pytest.mark.smoke
def test_CustomApp (page):
    CustomApp_obj = verticals(page)
    CustomApp_obj.CustomApp_options_clicking()    

   