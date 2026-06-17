from django.contrib import admin
from .models import ConstructionCompany, Building, Comment

admin.site.register(ConstructionCompany)
admin.site.register(Building)
admin.site.register(Comment)