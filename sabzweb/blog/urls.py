from django.urls import path
from . import views

app_name = "blog"
urlpatterns = [
    # first slide(Home page)
    path('', views.index, name='index'),
    # Post_List-> slide
    # path('posts/', views.Post_List, name='Post_list'),
    path('posts/', views.PostListView.as_view(), name='Post_list'),
    # path('posts/<int:id>', views.Post_detail, name="Post_detail")
    path('posts/<pk>', views.Post_detail, name="Post_detail"),
    path('posts/<post_id>/comment', views.post_comment, name="post_comment"),

    path('ticket/', views.ticket, name="ticket"),
    
    path('AddPost/', views.create_post, name="create_post"),
    path('Search/', views.post_search, name="post_search"),
    # 
    # 
]
