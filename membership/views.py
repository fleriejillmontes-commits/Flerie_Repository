from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Member
from .forms import MemberForm
from datetime import datetime

@login_required
def dashboard(request):
    query = request.GET.get('q')
    if query:
        members = Member.objects.filter(name__icontains=query) | Member.objects.filter(account_number__icontains=query)
    else:
        members = Member.objects.all()
    
    total_members = Member.objects.count()
    total_savings = Member.objects.aggregate(Sum('savings'))['savings__sum'] or 0
    total_cbu = Member.objects.aggregate(Sum('cbu'))['cbu__sum'] or 0
    current_period = datetime.now().strftime('%b %Y')
    
    context = {
        'members': members,
        'total_members': total_members,
        'total_savings': f"{total_savings:,.2f}",
        'total_cbu': f"{total_cbu:,.2f}",
        'current_period': current_period,
    }
    return render(request, 'membership/dashboard.html', context)

@login_required
def member_list(request):
    members = Member.objects.all()
    return render(request, 'membership/member_list.html', {'members': members})

@login_required
def reports(request):
    total_members = Member.objects.count()
    total_savings = Member.objects.aggregate(Sum('savings'))['savings__sum'] or 0
    total_cbu = Member.objects.aggregate(Sum('cbu'))['cbu__sum'] or 0
    
    gender_data = list(Member.objects.values('gender').annotate(count=Count('id')))
    membership_data = list(Member.objects.values('membership_type').annotate(count=Count('id')))
    occupation_data = list(Member.objects.values('occupation').annotate(count=Count('id')).order_by('-count')[:5])
    location_data = list(Member.objects.values('address').annotate(count=Count('id')).order_by('-count')[:5])
    trends_data = list(Member.objects.annotate(month=TruncMonth('created_at')).values('month').annotate(count=Count('id')).order_by('month'))
    
    context = {
        'total_members': total_members,
        'total_savings': total_savings,
        'total_cbu': total_cbu,
        'gender_data': gender_data,
        'membership_data': membership_data,
        'occupation_data': occupation_data,
        'location_data': location_data,
        'trends_data': trends_data,
    }
    return render(request, 'membership/reports.html', context)

@login_required
def settings_view(request):
    return render(request, 'membership/settings.html')

@login_required
def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member added successfully!')
            return redirect('dashboard')
    else:
        form = MemberForm()
    return render(request, 'membership/member_form.html', {'form': form, 'title': 'Add Member'})

@login_required
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member updated successfully!')
            return redirect('dashboard')
    else:
        form = MemberForm(instance=member)
    return render(request, 'membership/member_form.html', {'form': form, 'member': member, 'title': 'Edit Member'})

@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Member deleted successfully!')
        return redirect('dashboard')
    return render(request, 'membership/member_confirm_delete.html', {'member': member})

@login_required
def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, 'membership/member_detail.html', {'member': member})
