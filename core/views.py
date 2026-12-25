from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

@login_required
def post_login(request):
    # Decide where to send the user after login
    if request.user.is_staff:
        return redirect('/django-admin/')
    return redirect('/')   # change to your real dashboard/home URL
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Student, AdmissionInquiry, AcademyInfo, Announcement
from .forms import AdmissionInquiryForm
def home(request):
    form=AdmissionInquiryForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); messages.success(request,'Thank you! Your admission enquiry has been submitted.'); return redirect('home')
    return render(request,'core/home.html',{'courses':Course.objects.filter(is_active=True),'academy':AcademyInfo.objects.first(),'announcements':Announcement.objects.filter(is_published=True)[:3],'form':form})
def course_detail(request,slug): return render(request,'core/course_detail.html',{'course':get_object_or_404(Course,slug=slug,is_active=True)})
@login_required
def dashboard(request):
    return render(request,'core/dashboard.html',{'student_count':Student.objects.count(),'inquiry_count':AdmissionInquiry.objects.filter(is_contacted=False).count(),'course_count':Course.objects.count(),'students':Student.objects.select_related('enrolled_course').order_by('-admission_date')[:8],'inquiries':AdmissionInquiry.objects.select_related('course')[:8]})
@login_required
def students_page(request): return render(request,'core/students.html',{'students':Student.objects.select_related('enrolled_course').order_by('-admission_date')})
@login_required
def inquiries_page(request): return render(request,'core/inquiries.html',{'inquiries':AdmissionInquiry.objects.select_related('course')})
@login_required
def academy_page(request): return render(request,'core/academy.html',{'academy':AcademyInfo.objects.first()})
@login_required
def admin_courses(request): return render(request,'core/admin_courses.html',{'courses':Course.objects.all()})
# core/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

@login_required
def post_login(request):
    # decide where to send the user
    return redirect('home')   # replace with your real url name
