"""
URL configuration for Employee_managment_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from emp_app1 import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Homeview, name='home'),
    path('home/', views.Homeview),
    path('hr_login/',views.loginview,name='hr_login'),
    path('hr_manage/',views.hr_mangeview, name='hr_manage'),

    path('employee/',views.Employeeview,name='employee'),
    path('form/',views.Employee_view,name='form'),
    path('table/',views.table_view,name='table'),
    path('update/<int:id>',views.Updateview,name='update'),
    path('delete/<int:id>',views.Deleteview,name='delete'),
    path('latest_news/',views.Latest_newsview,name='latest_news'),
    path('latest_newstable/',views.latest_newstable_view,name='latest_newstable'),
    path('calender/',views.Calenderview,name='calender'),
    path('calendertable/',views.calendertable_view,name = 'calendertable'),
    path('download_csv/',views.Download_csv,name='download_csv'),
]
