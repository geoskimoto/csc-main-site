from django.shortcuts import render
from .forms import ContactForm


def index(request):
    return render(request, 'core/index.html')


def platform(request):
    return render(request, 'core/platform.html')


def portfolio(request):
    return render(request, 'core/portfolio.html')


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    success = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = ContactForm()  # fresh form after successful submit
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form, 'success': success})
