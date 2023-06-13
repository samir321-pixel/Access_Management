from django.contrib import admin

# Register your models here.
from .models import *


class LightAdmin(admin.ModelAdmin):
    list_display = [field.name for field in LightBulb._meta.fields]
    filter_horizontal = ()
    list_filter = [field.name for field in LightBulb._meta.fields]
    fieldsets = ()


admin.site.register(User)
admin.site.register(LightBulb, LightAdmin)
