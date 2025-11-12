from django.contrib import admin
from .models import *
from django_jalali.admin.filters import JDateFieldListFilter

# Inline
class CommentInline(admin.TabularInline):
    model= Comment
    extra= 0


class ImageInline(admin.TabularInline):
    model= Image
    extra= 1


# Register your models here.
# Create Personal PanelAdmin
admin.sites.AdminSite.site_header = "پنل مدیریت جنگو"
admin.sites.AdminSite.site_title = "پنل"
admin.sites.AdminSite.index_title = "پنل مدیریت"
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id','title', 'author', 'publish', 'status']
    ordering = ['author']
    list_filter = ['author', ('publish', JDateFieldListFilter), 'status']
    search_fields = ['author__username', 'title']
    raw_id_fields = ['author']
    date_hierarchy = 'publish'
    prepopulated_fields = {"slug":['title']}
    list_editable = ["status"]
    list_display_links = ['title']
    inlines=[CommentInline, ImageInline]
    
@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['name', 'message', 'subject', 'phone']    
    
    
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'post', 'create', 'updated', 'active']  
    list_filter = ['name', ('create', JDateFieldListFilter), ('updated', JDateFieldListFilter),'active']  
    search_fields = ['name', 'post', 'body']
    list_editable = ["active"]
    
    
@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['post','title', 'create']  
    
    