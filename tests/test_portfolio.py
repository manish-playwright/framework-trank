# test_portfolio.py

from pages.portfolio import portfolio

def test_portfolio(page):

    portfolio_obj = portfolio(page)

    portfolio_obj.portfolio_options_clicking()