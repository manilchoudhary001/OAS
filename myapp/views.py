from datetime import datetime
from django.contrib import messages
from django.shortcuts import render,redirect
from .models import*
# Create your views here.
def home(request):
    return render(request,'student/home.html')
def adminlogin(request):
    return render(request,'admin/adminlogin.html')
def loginsave(request):
   if request.method=="POST":
    username=request.POST.get('username')
    password=request.POST.get('password')
    user=Login.objects.filter(username=username,password=password).first()
    
    if user:
        if user.status=='active':
            request.session['adminid']=username
            return redirect('dashboard')
        else:
            return redirect('adminlogin')
    else:
        return redirect('adminlogin')
    return redirect('adminlogin')
def dashboard(request):
    return render(request,'admin/dashboard.html')
def adminlayout(request):
    return render(request,'admin/adminlayout.html')
def addsession(request):
    if request.method=="POST":
        session_name=request.POST.get('session_name')
        create_at=datetime.now()
        ab=Session(session_name=session_name,create_at=create_at)
        ab.save()
        messages.success(request,'Session Added Successfully')
        return redirect('addsession')
    return render(request,'admin/addsession.html')
def login(request):
    return render(request,'student/login.html')
def showsession(request):
    ab=Session.objects.all()
    return render(request,'admin/showsession.html',{'ab':ab})
def addcourse(request):
    if request.method=="POST":
        session_name=request.POST.get('session_name')
        course_name=request.POST.get('course_name')
        duration=request.POST.get('duration')
        course_fees=request.POST.get('course_fees')
        create_at=datetime.now()
        ab=tbl_course(session_name=session_name,course_name=course_name,duration=duration,course_fees=course_fees,create_at=create_at)
        ab.save()
        messages.success(request,'Course Added Successfully')
        return redirect('addcourse')
    return render(request,'admin/addcourse.html')
def deletesession(request, id):
    data=Session.objects.get(id=id)
    data.delete()
    return redirect('showsession')
def showcourse(request):
    ab=tbl_course.objects.all()
    return render(request,'admin/showcourse.html',{'ab':ab})
def deletecourse(request, id):
    data=tbl_course.objects.get(id=id)
    data.delete()
    return redirect('showcourse')
def editcourse(request, id):
    ab=tbl_course.objects.get(id=id)
    if request.method=="POST":
        session_name=request.POST.get('session_name')
        course_name=request.POST.get('course_name')
        duration=request.POST.get('duration')
        course_fees=request.POST.get('course_fees')
        ab.session_name=session_name
        ab.course_name=course_name
        ab.duration=duration
        ab.course_fees=course_fees
        ab.save()
        return redirect('showcourse')
    return render(request,'admin/editcourse.html',{'data':ab})
def editsession(request, id):
    ab=Session.objects.get(id=id)
    if request.method=="POST":
        session_name=request.POST.get('session_name')
        ab.session_name=session_name
        ab.save()
        return redirect('showsession')
    return render(request,'admin/editsession.html',{'data':ab})