from django.contrib import admin
from .models import *

# Register your models here.

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('ename','emp_id','designation','date','package','experience')
    search_fields = ('ename','designation')
admin.site.register(Employee,EmployeeAdmin)

class Latest_newsAdmin(admin.ModelAdmin):
    list_display = ('details',)

admin.site.register(Latest_news,Latest_newsAdmin)

class CalenderAdmin(admin.ModelAdmin):
    list_display=('date','occasion')
admin.site.register(Calender,CalenderAdmin)