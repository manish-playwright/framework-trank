from config import BASE_URL


class portfolio:

    def __init__(self, page):

        self.page = page

        # Portfolio
        self.Portfolio = page.locator('(//a[text()="Portfolio"])[1]')

        self.CMSWebsiteDev = page.locator(
            'a[href="https://www.tranktechnologies.com/cms-website-development-company"]'
        ).first

        self.EcommerceDev = page.locator(
            'a[href="https://www.tranktechnologies.com/ecommerce-web-development-company"]'
        ).first

        self.CustomWebAppDev = page.locator(
            'a[href="https://www.tranktechnologies.com/custom-web-portal-development-company"]'
        ).first

        self.IOSDev = page.locator(
            'a[href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]'
        ).first

        self.AndroidDev = page.locator(
            'a[href="https://www.tranktechnologies.com/android-mobile-app-development-company"]'
        ).first

        self.DownloadPortfolio = page.locator(
            '//a[contains(@href,"trank-profile.pdf")]'
        )

        self.portfolio_options = [

            self.CMSWebsiteDev,
            self.EcommerceDev,
            self.CustomWebAppDev,
            self.IOSDev,
            self.AndroidDev
        ]

    def portfolio_options_clicking(self):

        self.page.goto(BASE_URL)
        self.page.wait_for_load_state("domcontentloaded")
        self.Portfolio.click()

        self.page.wait_for_load_state("load")

        for i in self.portfolio_options:

            i.click(force=True)

            self.page.wait_for_load_state("load")

            print(self.page.title())

            self.page.go_back()