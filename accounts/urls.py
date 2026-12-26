
from django.urls import path
from .import views
urlpatterns=[
    path('register/',views.register,name='register'),
    path('logout/',views.logout,name='logout'),
    path('login/',views.login,name='login'),
    
    path('activate/<uidb64>/<token>/',views.activate,name='activate'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('',views.dashboard,name='dashboard'),
    path('forgotpassword/',views.forgotpassword,name='forgotpassword'),
    path('resetpw_validate/<uidb64>/<token>/',views.resetpw_validate,name='resetpw_validate'),
    path('resetpassword/',views.resetpassword,name='resetpassword'),
]
