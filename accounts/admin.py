from django.contrib import admin


from django.contrib.auth.admin import UserAdmin
# Register your models here.
from .models import Account

class AccountAdmin(UserAdmin):
    
    #making password of custom usermodel read only(unchangeable)
    list_display= ('email','first_name','last_name','username','last_login','date_joined','is_active')
   
    list_display_links=('email','first_name','last_name') # can click any of these and go to their list
    readonly_fields=('last_login','date_joined')    #non editable
    ordering=('date_joined',) 
    
    filter_horizontal=()
    list_filter=()
    fieldsets=() # makes password read only i.e. non editable
    
admin.site.register(Account,AccountAdmin)

