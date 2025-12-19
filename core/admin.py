from django.contrib import admin
from image_cropping import ImageCroppingMixin
from .models import Project, Client, Contact, Newsletter


@admin.register(Project)
class ProjectAdmin(ImageCroppingMixin, admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Client)
class ClientAdmin(ImageCroppingMixin, admin.ModelAdmin):
    list_display = ('name', 'designation')
    search_fields = ('name', 'designation')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'mobile', 'city')


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ('email',)