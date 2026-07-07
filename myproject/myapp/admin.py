from django.contrib import admin
from  myapp.models import Person


# Register your models here.
class ManagePerson(admin.ModelAdmin):
    list_display = [ 'name', 'age','date']

admin.site.register(Person,ManagePerson)