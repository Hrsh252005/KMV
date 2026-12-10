from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from apps.core.models import ClientProfile
from .forms import ClientLoginForm, ClientRegistrationForm

User = get_user_model()     

def client_login(request):
    if request.user.is_authenticated:
        return redirect('portal:dashboard')

    form = ClientLoginForm(request=request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)

        # Remember Me session management
        if form.cleaned_data.get('remember_me'):
            request.session.set_expiry(60 * 60 * 24 * 30)  # 30 days
        else:
            request.session.set_expiry(0)  # Expires when browser closes

        next_url = request.GET.get('next')
        return redirect(next_url or 'portal:dashboard')

    return render(request, 'portal/login.html', {'form': form})

def client_register(request):
    if request.user.is_authenticated:
        return redirect('portal:dashboard')

    form = ClientRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email']
        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=form.cleaned_data['first_name'].strip(),
            last_name=form.cleaned_data['last_name'].strip(),
            password=form.cleaned_data['password'],
        )
        ClientProfile.objects.create(user=user)
        login(request, user, backend='apps.core.backends.EmailBackend')
        request.session.set_expiry(0)
        messages.success(request, 'Welcome to Keesha Mortgage Vault! Your client account is ready.')
        return redirect('portal:dashboard')

    return render(request, 'portal/register.html', {'form': form})

@require_POST
def client_logout(request):
    logout(request)
    return redirect('portal:login')


@login_required
def dashboard(request):
    return render(request, 'portal/dashboard.html')
