from django.http import JsonResponse
from django.shortcuts import render
from django.templatetags.static import static
from django.views.decorators.http import require_POST
from .models import GuideLead

def home(request):
    return render(request, 'public/home.html')

GUIDES_CATALOG = [
    {
        'slug': 'first-time-buyer',
        'title': 'The Ultimate First-Time Buyer Roadmap',
        'badge': 'First-Time Buyers',
        'pages': '18 Pages • PDF',
        'description': (
            'A step-by-step walkthrough from saving your deposit and checking credit health '
            'to Agreement in Principle, surveys, and collecting your keys.'
        ),
        'highlights': [
            'Deposit & hidden closing cost checklist',
            'How lenders calculate affordability',
            'Step-by-step offer-to-completion timeline',
        ],
        'file_url': static('guides/first-time-buyer-roadmap.pdf'),
    },
    {
        'slug': 'smart-remortgager',
        'title': "The Smart Remortgager's Guide",
        'badge': 'Homeowners & Switchers',
        'pages': '14 Pages • PDF',
        'description': (
            'Avoid slipping onto your lender’s expensive Standard Variable Rate. Learn when to lock '
            'in a new deal, how early repayment charges work, and how to release equity safely.'
        ),
        'highlights': [
            '6-month rate-lock timing strategy',
            'Product transfer vs. full remortgage comparison',
            'Documents needed for fast underwriting',
        ],
        'file_url': static('guides/smart-remortgager-guide.pdf'),
    },
]

def guides_library(request):
    return render(request, 'public/guides.html', {'guides': GUIDES_CATALOG})

@require_POST
def capture_guide_lead(request):
    first_name = request.POST.get('first_name', '').strip()
    email = request.POST.get('email', '').strip()
    guide_slug = request.POST.get('guide_slug', '').strip()

    guide_map = {g['slug']: g for g in GUIDES_CATALOG}

    if not first_name or not email or guide_slug not in guide_map:
        return JsonResponse({'success': False, 'error': 'Please enter a valid first name and email.'}, status=400)

    GuideLead.objects.create(
        first_name=first_name,
        email=email,
        guide_slug=guide_slug,
    )

    selected_guide = guide_map[guide_slug]
    return JsonResponse({
        'success': True,
        'download_url': selected_guide['file_url'],
        'title': selected_guide['title'],
    })