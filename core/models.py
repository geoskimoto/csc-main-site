from django.db import models


class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    club_name = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} — {self.club_name} ({self.created_at.date()})"


class HomePage(SingletonModel):
    # Hero
    hero_headline = models.CharField(max_length=200, default='Software Built for Communities, Not Corporations')
    hero_subtext = models.TextField(default='Third Places builds custom booking and membership management systems for private clubs — tailored exactly to how your club works.')
    hero_btn_primary = models.CharField(max_length=50, default='Get in Touch')
    hero_btn_secondary = models.CharField(max_length=50, default='See Our Work')

    # Problem section
    problem_title = models.CharField(max_length=200, default='Why Generic Software Falls Short')
    problem_subtitle = models.TextField(default="Private member clubs aren't hotels. Off-the-shelf tools treat them like they are.")
    problem_1_icon = models.CharField(max_length=10, default='🏗️')
    problem_1_title = models.CharField(max_length=200, default="Generic software doesn't fit club culture")
    problem_1_text = models.TextField(default="Off-the-shelf systems are built for hotels, not members. Every workaround erodes the experience your club deserves.")
    problem_2_icon = models.CharField(max_length=10, default='💸')
    problem_2_title = models.CharField(max_length=200, default='Large vendors overcharge small clubs')
    problem_2_text = models.TextField(default="Enterprise pricing for features you'll never use. Your dues shouldn't be subsidizing software built for resort chains.")
    problem_3_icon = models.CharField(max_length=10, default='📞')
    problem_3_title = models.CharField(max_length=200, default='No personal support')
    problem_3_text = models.TextField(default="Ticket queues instead of someone who picks up the phone. We're built different — you'll always reach a real person.")

    # Feature pillars section
    feature_title = models.CharField(max_length=200, default='Everything Your Club Needs')
    feature_subtitle = models.TextField(default='A complete platform built around how member clubs actually operate.')
    feature_1_icon = models.CharField(max_length=10, default='👥')
    feature_1_title = models.CharField(max_length=200, default='Member & Family Management')
    feature_1_text = models.TextField(default='Invitation-only registration, family profiles, and guest management — all under one account.')
    feature_2_icon = models.CharField(max_length=10, default='🛏️')
    feature_2_title = models.CharField(max_length=200, default='Room Booking & Payments')
    feature_2_text = models.TextField(default='Real-time availability, cart checkout, Stripe integration, and internal wallet credits.')
    feature_3_icon = models.CharField(max_length=10, default='📋')
    feature_3_title = models.CharField(max_length=200, default='Annual Subscriptions')
    feature_3_text = models.TextField(default='Membership tiers, invoicing, auto-renew, and fiscal year reporting built in from day one.')
    feature_4_icon = models.CharField(max_length=10, default='📊')
    feature_4_title = models.CharField(max_length=200, default='Admin & Financial Tools')
    feature_4_text = models.TextField(default='Booking admin tools, financial dashboards, and a configurable notification system.')

    # Mission strip
    mission_quote = models.TextField(default='Third places are where community lives — between home and work, neighbors become friends. We build the software that keeps these places thriving.')
    mission_attribution = models.CharField(max_length=300, default='— inspired by Ray Oldenburg, The Great Good Place')

    # CTA
    cta_headline = models.CharField(max_length=200, default='Ready to modernize your club?')
    cta_subtext = models.TextField(default="No sales pitch — just a conversation about whether we're a good fit.")
    cta_btn = models.CharField(max_length=50, default='Contact Us')

    class Meta:
        verbose_name = 'Home Page'

    def __str__(self):
        return 'Home Page Content'


class AboutPage(SingletonModel):
    # Page header
    page_header_title = models.CharField(max_length=200, default='About Third Places')
    page_header_subtitle = models.TextField(default="Software built for communities, by someone who's part of one.")

    # The Name section
    the_name_title = models.CharField(max_length=200, default='The Name')
    the_name_body = models.TextField(default='Ray Oldenburg coined "third places" to describe the social environments — beyond home (first place) and work (second place) — where community naturally forms: the corner bar, the coffee shop, the mountain ski lodge. These are the places that make a neighborhood feel like home.\n\nThird Places LLC exists to keep these spaces thriving by giving them software that actually fits. The name isn\'t just branding — it\'s the whole reason this company exists.')

    # Our Mission section
    mission_title = models.CharField(max_length=200, default='Our Mission')
    mission_body = models.TextField(default="We build software for communities, not for profit margins.\n\nWe'll work with nearly any club regardless of member count or budget. We price fairly because access to good tools shouldn't be reserved for large clubs with large wallets. We are a social benefit company — yes, we need to make a living, but we're here to serve.\n\nIf your club is small, volunteer-run, and cash-strapped, we want to hear from you anyway. We'd rather find a way to make it work than watch a community struggle with software that was never built for them.")

    # How We Work section
    how_we_work_title = models.CharField(max_length=200, default='How We Work')
    how_we_work_1_lead = models.CharField(max_length=100, default='We listen first.')
    how_we_work_1_text = models.TextField(default="Every club has a culture. We learn yours before writing a line of code. No templates forced on you, no assumptions about how you operate.")
    how_we_work_2_lead = models.CharField(max_length=100, default='We build custom.')
    how_we_work_2_text = models.TextField(default="No one-size-fits-all. What we deliver is shaped entirely around how your club actually works — not how we think it should work.")
    how_we_work_3_lead = models.CharField(max_length=100, default='We stay involved.')
    how_we_work_3_text = models.TextField(default="This isn't a handoff-and-goodbye arrangement. Ongoing support, adjustments as your needs change, and someone you can actually reach.")

    # Background section
    background_title = models.CharField(max_length=200, default='Background')
    background_body = models.TextField(default="Third Places was founded by a club member who got tired of watching small clubs struggle with software built for hotels. The frustration was personal — watching volunteers spend hours coordinating bookings by email, and watching leadership pass on good systems because the pricing was absurd.\n\nWe combine a background in data science and systems thinking with hands-on club experience to build systems that are both technically solid and deeply practical. We've been members. We know what the person making a Friday-night booking actually needs — and it's not a 47-step checkout form designed for a resort chain.")

    # Sidebar
    sidebar_title = models.CharField(max_length=100, default='What We Believe')

    # Mission strip
    mission_strip_quote = models.TextField(default='The character of a third place is determined above all else by its regular clientele and is marked by a playful, witty ambiance. Without such places, the urban area fails to nourish the kinds of relationships and the diversity of human contact that are the essence of the city.')
    mission_strip_attribution = models.CharField(max_length=300, default='— Ray Oldenburg, The Great Good Place (1989)')

    # CTA
    cta_headline = models.CharField(max_length=200, default="Let's talk about your club.")
    cta_subtext = models.TextField(default='No obligation, no sales pitch — just a conversation about fit.')
    cta_btn = models.CharField(max_length=50, default='Start a Conversation')

    class Meta:
        verbose_name = 'About Page'

    def __str__(self):
        return 'About Page Content'


class CoreValue(models.Model):
    about_page = models.ForeignKey(AboutPage, on_delete=models.CASCADE, related_name='core_values')
    title = models.CharField(max_length=200)
    text = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class PlatformPage(SingletonModel):
    page_header_title = models.CharField(max_length=200, default='The Platform')
    page_header_subtitle = models.TextField(default='Every feature purpose-built for private member clubs. No bloat, no compromises.')
    cta_headline = models.CharField(max_length=200, default='Want to see it in action?')
    cta_subtext = models.TextField(default="Check out our live proof-of-concept or get in touch to talk about your club's needs.")

    class Meta:
        verbose_name = 'Platform Page'

    def __str__(self):
        return 'Platform Page Content'


class PlatformFeature(models.Model):
    page = models.ForeignKey(PlatformPage, on_delete=models.CASCADE, related_name='features')
    emoji = models.CharField(max_length=10)
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class PortfolioPage(SingletonModel):
    # Page header
    page_header_label = models.CharField(max_length=100, default='Case Study')
    page_header_title = models.CharField(max_length=200, default='Cascade Ski Club')
    page_header_subtitle = models.TextField(default='Government Camp, Oregon — Private member ski lodge, volunteer-run since 1937.')

    # About the club
    about_title = models.CharField(max_length=200, default='About the Club')
    about_body = models.TextField(default="Cascade Ski Club is a private, invitation-only member ski lodge located at Government Camp on Mount Hood. Volunteer-run with a tight-knit community of families and skiers, CSC coordinates hundreds of room-nights each season across multiple bunk rooms and private spaces.\n\nBefore this project, booking coordination happened through a patchwork of email threads, spreadsheets, and manual payments. Leadership needed a modern system that fit the club's culture — invitation-only, family-centric, and priced fairly by membership tier.")

    # What was built
    what_built_title = models.CharField(max_length=200, default='What Was Built')
    what_built_body = models.TextField(default="A fully custom booking and membership management system — member portal, admin tools, financial reporting, and Stripe-backed payments. Every feature was designed around how Cascade Ski Club actually operates, not how a hotel chain does.")

    # Key features section
    key_features_title = models.CharField(max_length=200, default='Key Custom Features')

    # Demo CTA box
    demo_cta_headline = models.CharField(max_length=200, default='See It Live')
    demo_cta_subtext = models.TextField(default='The proof-of-concept is live and open for exploration. Walk through the member portal, booking flow, and admin tools yourself.')
    demo_url = models.URLField(default='https://csc-booking-test.3rdplaces.io')
    demo_btn = models.CharField(max_length=50, default='View Live Demo')
    demo_note = models.CharField(max_length=200, default='Demo credentials available on request.')

    # Project sidebar details
    sidebar_client = models.CharField(max_length=200, default='Cascade Ski Club')
    sidebar_location = models.CharField(max_length=200, default='Government Camp, OR')
    sidebar_club_type = models.CharField(max_length=200, default='Private ski lodge, invitation-only')
    sidebar_system = models.CharField(max_length=200, default='Full booking + membership platform')
    sidebar_status = models.CharField(max_length=50, default='Live')

    # Screenshots section
    screenshots_title = models.CharField(max_length=200, default='Platform Screenshots')
    screenshots_subtitle = models.TextField(default='A look at key interfaces from the live system.')

    # CTA
    cta_headline = models.CharField(max_length=200, default='Want something like this for your club?')
    cta_subtext = models.TextField(default="Every system we build is custom. Let's talk about what yours needs.")
    cta_btn = models.CharField(max_length=50, default='Get in Touch')

    class Meta:
        verbose_name = 'Portfolio Page'

    def __str__(self):
        return 'Portfolio Page Content'


class PortfolioFeature(models.Model):
    page = models.ForeignKey(PortfolioPage, on_delete=models.CASCADE, related_name='features')
    text = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.text[:60]
