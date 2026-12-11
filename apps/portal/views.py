from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from apps.core.models import ClientProfile
from .forms import ClientLoginForm, ClientRegistrationForm, VaultDocumentUploadForm
from .models import VaultDocument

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

SLOT_METADATA = [
    {
        'key': VaultDocument.Category.PHOTO_ID,
        'number': '01',
        'title': 'Photo ID (Passport / Driving Licence)',
        'guidance': 'Clear colour scan or photo of your valid passport photo page or full UK driving licence.',
    },
    {
        'key': VaultDocument.Category.PROOF_OF_ADDRESS,
        'number': '02',
        'title': 'Proof of Address',
        'guidance': 'Utility bill, council tax bill, or bank statement dated within the last 3 months.',
    },
    {
        'key': VaultDocument.Category.PAYSLIPS,
        'number': '03',
        'title': "Last 3 Months' Payslips",
        'guidance': 'Your 3 most recent consecutive monthly payslips showing gross and net pay.',
    },
    {
        'key': VaultDocument.Category.P60_ACCOUNTS,
        'number': '04',
        'title': 'P60 / Year-End Accounts',
        'guidance': 'Most recent P60 certificate (employed) or last 2 years SA302/Year-End Accounts (self-employed).',
    },
]

@login_required
def dashboard(request):
    user_docs = VaultDocument.objects.filter(client=request.user)
    slots = []
    completed_slots = 0

    for meta in SLOT_METADATA:
        docs_in_slot = [d for d in user_docs if d.category == meta['key']]
        if docs_in_slot:
            completed_slots += 1
        slots.append({**meta, 'documents': docs_in_slot})

    return render(request, 'portal/dashboard.html', {
        'slots': slots,
        'completed_slots': completed_slots,
        'total_slots': len(SLOT_METADATA),
    })


@login_required
@require_POST
def upload_document(request):
    form = VaultDocumentUploadForm(request.POST, request.FILES)
    if form.is_valid():
        doc = form.save(commit=False)
        doc.client = request.user
        doc.original_filename = request.FILES['file'].name
        doc.save()
        messages.success(request, f'"{doc.original_filename}" uploaded to your vault.')
    else:
        for errors in form.errors.values():
            for err in errors:
                messages.error(request, err)
    return redirect('portal:dashboard')


@login_required
@require_POST
def delete_document(request, doc_id):
    doc = get_object_or_404(VaultDocument, id=doc_id, client=request.user)
    if doc.status == VaultDocument.Status.APPROVED:
        messages.error(request, 'Verified documents cannot be deleted. Contact your broker to replace.')
    else:
        filename = doc.original_filename
        doc.file.delete(save=False)
        doc.delete()
        messages.success(request, f'Removed "{filename}" from your vault.')
    return redirect('portal:dashboard')