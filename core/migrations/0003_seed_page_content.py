from django.db import migrations


def seed_content(apps, schema_editor):
    HomePage = apps.get_model('core', 'HomePage')
    AboutPage = apps.get_model('core', 'AboutPage')
    CoreValue = apps.get_model('core', 'CoreValue')
    PlatformPage = apps.get_model('core', 'PlatformPage')
    PlatformFeature = apps.get_model('core', 'PlatformFeature')
    PortfolioPage = apps.get_model('core', 'PortfolioPage')
    PortfolioFeature = apps.get_model('core', 'PortfolioFeature')

    HomePage.objects.get_or_create(pk=1)
    about = AboutPage.objects.create(pk=1)

    core_values = [
        ('Community over profit', 'Technology should serve the people using it, not extract value from them.'),
        ('Custom over generic', 'Every club is different. Software should reflect that, not flatten it.'),
        ('Fair pricing always', 'Small clubs deserve the same quality tools as large ones. We price accordingly.'),
        ('Real support', 'Not a ticket queue. A person who picks up the phone and knows your system.'),
    ]
    for i, (title, text) in enumerate(core_values):
        CoreValue.objects.create(about_page=about, title=title, text=text, order=i)

    platform = PlatformPage.objects.create(pk=1)
    platform_features = [
        ('🔐', 'Invitation-Only Registration', "No open signups. Admins control exactly who joins — new members receive a unique invitation link. Supports full family registration in a single guided flow, keeping onboarding smooth without creating multiple separate accounts."),
        ('👨\u200d👩\u200d👧\u200d👦', 'Family Profiles', "Primary member, spouse, and children all live under one account. Children don't need separate logins — bookings, subscriptions, and invoices are managed at the family level. Guest management is included for non-member visitors."),
        ('🛏️', 'Room & Bunk Booking', "Real-time availability search by date range with per-occupant room assignment. A 15-minute cart hold prevents double-booking without requiring members to rush through checkout. Supports multiple room types, bunk configurations, and lodge-specific layouts."),
        ('🏷️', 'Membership-Based Pricing', "Nightly rates vary by membership tier, not just room type — because your club's pricing rules are yours. Configure different rates for full members, associate members, or any custom tier. Pricing logic is built in, not bolted on."),
        ('💳', 'Stripe Payment Integration', "Card payments, internal wallet credits, or split payments — members choose at checkout. Fully PCI compliant: no card data is ever stored locally. Stripe handles all sensitive payment processing while we handle the club-specific logic around it."),
        ('💰', 'Member Wallet System', "Internal credit system integrated with every transaction. Refunds go to wallet first rather than triggering Stripe reversals — faster for members, simpler for admins. Members can add funds directly via Stripe at any time."),
        ('📋', 'Annual Membership Subscriptions', "Fiscal year billing cycle with multiple membership tiers and proration support. Family dependent subscriptions are handled automatically. Renewals, upgrades, and lapsed member management are all built in."),
        ('📄', 'Invoicing System', "Unified invoices covering both bookings and subscriptions — one document, not two. PDF export and email delivery are built in. Members can view their full invoice history from their dashboard."),
        ('🔧', 'Admin Booking Tools', "Book on behalf of any member, apply price overrides, or create complimentary bookings. Admins can extend cart reservation time and temporarily toggle double-booking restrictions for special situations — without touching code."),
        ('📊', 'Financial Dashboard', "Fiscal year revenue reporting with breakdowns by membership type, room type, and date range. CSV export for treasurer reports. Designed to answer the questions club leadership actually asks, not generic accounting metrics."),
        ('🔔', 'Notification System', "In-app and email notifications for booking confirmations, payment receipts, and membership renewals. Admin-configurable templates — no code changes needed to update messaging. Banner alerts for lodge closures, maintenance, or critical announcements."),
        ('🛠️', 'Maintenance Reporting', "Members submit lodge maintenance issues directly through the portal. Staff tracks each report through acknowledgment, in-progress, and resolved states. Keeps communication organized without relying on email threads."),
        ('⚙️', 'Configurable System Settings', "Toggle features, adjust booking windows, update pricing rules, and modify notification templates directly from the admin dashboard — no code deployment needed. Your club's configuration belongs to your club."),
    ]
    for i, (emoji, title, desc) in enumerate(platform_features):
        PlatformFeature.objects.create(page=platform, emoji=emoji, title=title, description=desc, order=i)

    portfolio = PortfolioPage.objects.create(pk=1)
    portfolio_features = [
        'Invitation-only registration with family onboarding in a single flow',
        'Membership-type-based nightly pricing (different rates per tier)',
        '15-minute cart reservations to prevent double-booking',
        'Internal wallet system with Stripe-backed funding and wallet-first refunds',
        'Admin booking override tools: double-booking toggle, extended booking window',
        'Fiscal-year financial dashboard with revenue breakdowns by membership and room type',
        'Bed list calendar showing lodge occupancy by date',
    ]
    for i, text in enumerate(portfolio_features):
        PortfolioFeature.objects.create(page=portfolio, text=text, order=i)


def unseed_content(apps, schema_editor):
    for model_name in ('HomePage', 'AboutPage', 'PlatformPage', 'PortfolioPage'):
        apps.get_model('core', model_name).objects.filter(pk=1).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_aboutpage_homepage_platformpage_portfoliopage_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_content, unseed_content),
    ]
