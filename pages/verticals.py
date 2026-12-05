from config import BASE_URL


class verticals:
    def __init__(self,page):
        self.page = page
        # Verticals  
        self.vr = page.locator('(//a[text()="Verticals"])[1]')
        #Trading    
        self.tr = page.locator('//strong[text()="Trading"]')
        #Stock Trading
        self.Stocktr = page.locator('//a[contains(@href,"stock-trading-mobile-app-development")]').first
        # Paper Trading
        self.Papertr = page.locator('//a[contains(@href,"paper-trading-app-development")]').first
        #  CFD Trading
        self.CFDtr = page.locator('//a[contains(@href,"cfd-trading-app-development")]').first
        #  Trading App Development
        self.TradingAppDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
   
        #  Algo Trading
        ##self.Algotr = page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.Algotr = page.locator('//a[contains(@href,"algo-trading-app-development")]').first
    
        # custom-trading-software-development
        self.TradingSoftwareDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
    
        #  Web Portal Trading
        self.WebPortaltr = page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')

        self.trading_options = [self.Stocktr , self.Papertr, self.CFDtr, self.TradingAppDevtr, self.Algotr, self.TradingSoftwareDevtr, self.WebPortaltr]
  

        #  Retail and Ecommerce 
        self.RetailEcom = page.locator('//strong[text()="Retail and Ecommerce"]')

        # eCommerce Website Development    
        self.EcomWebsiteDev = page.locator('//a[contains(@href,"ecommerce-web-development-company")]').first
   
        # eCommerce App Development
        self.EcomAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')

        self.retailEcommerce_options = [self.EcomWebsiteDev, self.EcomAppDev]
  
    
        # Health Care 
        self.Healthcare = page.locator('//strong[text()="Healthcare"]')

        # Diet and Nutritions
        self.DietAndNutri = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
    
        #  Health tracking app
        self.HealthTrackingapp = page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')

        self.healthcare_options = [self.DietAndNutri, self.HealthTrackingapp]

        # Fintech
        self.Fintech = page.locator('//strong[text()="Fintech"]')

        #  POS      
        self.Pos = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')

        # Crypto Currency
        self.Crypto = page.locator('//a[contains(@href,"cryptocurrency-mobile-app-development")]').first

        self.fintech_options = [self.Pos, self.Crypto]
  

        # Custom Application
        self.CustomApp = page.locator('//strong[text()="Custom App"]')

        # Desktop Application Development    
        self.DesktopAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')

        #HRM Development    
        self.HRMDev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
    
        #Travel    
        self.Tarvel = page.locator('//a[contains(@href,"travel-mobile-app-development")]').first
    
        #Dating App Development    
        self.DatingAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
    
        #CRM Development USA
        self.CRMDevUSA = page.locator('a[href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"]').first
    
        #CRM Development
        self.CRMDev = page.locator('a[href="https://www.tranktechnologies.com/custom-crm-development-company"]').first
    
        #ERP App Development   
        self.ERPAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')

        #E-Learning   
        self.ELearning = page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
    
        #Real Estate
        self.RealEstate = page.locator('a[href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"]').first

        self.CustomApp_options = [self.DesktopAppDev, self.HRMDev, self.Tarvel, self.DatingAppDev, self.CRMDevUSA, self.CRMDev, self.ERPAppDev, self.ELearning, self.RealEstate]

    def ensure_home(self):
        self.page.goto(BASE_URL, wait_until="commit", timeout=60000)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)
        if self.page.url == "about:blank":
            self.page.goto(BASE_URL, wait_until="commit", timeout=60000)

    def trading_options_clicking(self):
        self.ensure_home()
        for i in self.trading_options:
            self.vr.hover()
            self.tr.hover()
            i.click(force=True)
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def retail_options_clicking(self):
        self.ensure_home()
        for i in self.retailEcommerce_options:
            self.vr.hover()
            self.RetailEcom.hover()
            i.click(force=True)
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def healthcare_options_clicking(self):
            self.ensure_home()
            for i in self.healthcare_options:
                self.vr.hover()
                self.page.wait_for_load_state("load")
                self.Healthcare.hover()
                i.click(force=True)
                self.page.wait_for_load_state("load")
                self.page.go_back()

    def fintech_options_clicking(self):
                self.ensure_home()
                for i in self.fintech_options:
                    self.vr.hover()
                    self.Fintech.hover()
                    i.click(force=True)
                    self.page.wait_for_load_state("load")
                    self.page.go_back()

    def CustomApp_options_clicking(self):
                for i in self.CustomApp_options:
                    self.ensure_home()
                    self.vr.hover()
                    self.CustomApp.hover()
                    i.click(force=True)
                    self.page.wait_for_load_state("load")
                    self.page.go_back()
