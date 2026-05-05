from .models import HomePage, AboutPage, PlatformPage, PortfolioPage


def page_content(request):
    return {
        'home': HomePage.get_solo(),
        'about': AboutPage.get_solo(),
        'platform_page': PlatformPage.get_solo(),
        'portfolio_page': PortfolioPage.get_solo(),
    }
