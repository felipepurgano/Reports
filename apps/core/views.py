from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from apps.reports.models import Report


@login_required(login_url='auth:login')
def dashboard(request):
    """Dashboard inicial da aplicação."""
    reports = Report.objects.filter(is_active=True).order_by('-created_at')[:10]
    
    context = {
        'total_reports': Report.objects.filter(is_active=True).count(),
        'recent_reports': reports,
    }
    
    return render(request, 'dashboard.html', context)
