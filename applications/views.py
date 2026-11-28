
from django.shortcuts import render, redirect
from .forms import JobApplicationForm
from django.shortcuts import render, redirect, get_object_or_404
from .forms import JobApplicationForm
from .models import JobApplication
from django.db.models import Count
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages
import csv
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserChangeForm
from django import forms
from django.contrib.auth.models import User

@login_required
def edit_application(request, id):
    application = get_object_or_404(
    JobApplication,
    id=id,
    user=request.user
)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)

        if form.is_valid():
            form.save()
            return redirect('application_list')

    else:
        form = JobApplicationForm(instance=application)

    return render(
        request,
        'applications/edit_application.html',
        {'form': form, 'application': application}
    )


def view_application(request, id):
    application = get_object_or_404(JobApplication, id=id)

    return render(
        request,
        'applications/view_application.html',
        {'application': application}
    )


@login_required
def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()

            messages.success(
                request,
                'Application added successfully!'
            )

            return redirect('application_list')

        else:
            print("FORM ERRORS:", form.errors)

    else:
        form = JobApplicationForm()

    return render(
        request,
        'applications/add_application.html',
        {'form': form}
    )

from .models import JobApplication




def application_list(request):

    applications = JobApplication.objects.filter(user=request.user)

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')

    if search_query:
        applications = applications.filter(
            Q(company_name__icontains=search_query) |
            Q(job_role__icontains=search_query)
        )

    if status_filter:
        applications = applications.filter(status=status_filter)

    applications = applications.order_by('-application_date')

    # Pagination: 5 applications per page
    paginator = Paginator(applications, 5)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'applications': page_obj,
        'page_obj': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
    }

    return render(
        request,
        'applications/application_list.html',
        context
    )


@login_required
def delete_application(request, id):
    application = get_object_or_404(JobApplication, id=id)

    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Application deleted successfully!')
        return redirect('application_list')

    return render(
        request,
        'applications/delete_application.html',
        {'application': application}
    )

@login_required
def dashboard(request):

    user_applications = JobApplication.objects.filter(user=request.user)

    total_applications = user_applications.count()

    applied_count = user_applications.filter(status='Applied').count()

    interview_count = JobApplication.objects.filter(
        status='Interview'
    ).count()

    selected_count = JobApplication.objects.filter(
        status='Selected'
    ).count()

    rejected_count = JobApplication.objects.filter(
        status='Rejected'
    ).count()
    recent_applications = user_applications.order_by(
    '-application_date'
)[:5]   

    context = {
        'total_applications': total_applications,
        'applied_count': applied_count,
        'interview_count': interview_count,
        'selected_count': selected_count,
        'rejected_count': rejected_count,
        'recent_applications': recent_applications,
    }

    return render(
        request,
        'applications/dashboard.html',
        context
    )

def view_application(request, id):
    application = get_object_or_404(JobApplication, id=id)

    return render(
        request,
        'applications/view_application.html',
        {'application': application}
    )
@login_required
def export_applications(request):
    applications = JobApplication.objects.filter(
    user=request.user
).order_by('-application_date')
    

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename="job_applications.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Company Name',
        'Job Role',
        'Job Location',
        'Job Type',
        'Salary',
        'Application Date',
        'Status'
    ])

    for job in applications:
        writer.writerow([
            job.company_name,
            job.job_role,
            job.job_location,
            job.job_type,
            job.salary,
            job.application_date,
            job.status
        ])

    return response


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
        else:
            print("REGISTRATION ERRORS:", form.errors)

    else:
        form = UserCreationForm()

    return render(
        request,
        'applications/register.html',
        {'form': form}
    )

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(
        request,
        'applications/login.html',
        {'form': form}
    )


def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')

@login_required
def profile(request):
    return render(
        request,
        'applications/profile.html'
    )
@login_required
def edit_profile(request):
    if request.method == 'POST':
        request.user.email = request.POST.get('email', '')
        request.user.save()

        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')

    return render(
        request,
        'applications/edit_profile.html'
    )