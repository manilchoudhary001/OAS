from django.urls import path
from .views import*

urlpatterns=[
path('',home,name='home'),
path('adminlogin',adminlogin,name='adminlogin'),
path('loginsave',loginsave,name='loginsave'),
path('dashboard',dashboard,name='dashboard'),
path('adminlayout',adminlayout,name='adminlayout'),
path('addsession',addsession,name='addsession'),
path('login',login,name='login'),
path('showsession',showsession,name='showsession'),
path('addcourse',addcourse,name='addcourse'),
path('deletesession/<int:id>/',deletesession,name='deletesession'),
path('showcourse',showcourse,name='showcourse'),
path('deletecourse/<int:id>/',deletecourse,name='deletecourse'),
path('editcourse/<int:id>/',editcourse,name='editcourse'),
path('editsession/<int:id>/',editsession,name='editsession')
]