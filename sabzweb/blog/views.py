from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404
from . models import *
from . forms import *
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView, DetailView
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank, TrigramSimilarity


# Create your views here.
def index(request):
    return render(request, "blog/index.html")

# def Post_List(request):
#     posts = Post.published.all()
#     paginator = Paginator(posts, 2)
#     page_number = request.GET.get('page', 1)
#     posts = paginator.page(page_number)
#     context ={
#         'posts':posts
#     }
#     return render(request, "blog/list.html", context)

class PostListView(ListView):
    # یک متغیری تعریف شده که به جای این عمه پست ها را نمایش بدهد .پست های انتشار یافته را نمایش می دهد
    queryset = Post.published.all()
    # چندتا تو هر صفحه پست نشون بده
    paginate_by = 2
    # ادرس گرفت که چه تمپلیتی رو نشون بدم
    template_name = "blog/list.html"
    # تمام پست های انتشار یافته رو داخل متغیر posts(ذخیره می کنیم)
    context_object_name = "posts"
    
    
# datails of a ppst
import datetime
def Post_detail(request, pk):
    post = get_object_or_404(Post, id=pk, status = Post.Status.PUBLISHED)
    comments = post.comments.filter(active=True)
    form = CommentForm()
    context = {
        'post': post,
        'form': form,
        'comments': comments,
        'new_date': datetime.datetime.now()
    }
    return render(request, "blog/detail.html", context)  

# class PostDetailView(DetailView):
#     model = Post
#     template_name = "blog/detail.html"


def ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            ticket_obj = Ticket.objects.create(message=cd['message'], name=cd['name'], 
                                               email=cd['email'], phone=cd['phone'], 
                                               subject=cd['subject'])
            # ریدایرکت کردن باعث میشه بره به صفحه بعدی
            return redirect("blog:index")
    else:
        form = TicketForm()
    
    return render(request, "forms/ticket.html", {'form':form})  

@require_POST
def post_comment(request, post_id):
    post = get_object_or_404(Post, id= post_id, status= Post.Status.PUBLISHED)
    comment = None 
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()  
    context={
        'post': post,
        'form': form,
        'comment': comment
    } 
    return render(request, "forms/comment.html", context)


def create_post(request):
    success = False
    if request.method == 'POST':
        form = PostForm(data=request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            # post.author = request.user
            post.save()
            success = True
            form = PostForm()
        else:
            success= False
    else:
        form = PostForm()        
        
    context= {
        'success':success,
        'form':form
    }
    return render(request, "forms/add_post.html", context)



def post_search(request):
    query= None
    result= []
    if 'query' in request.GET:
        form= SearchForm(data=request.GET)
        if form.is_valid():
            query=form.cleaned_data['query']
            # result= Post.published.filter(Q(description__search=query) | Q(title__search=query))
            # search_query= SearchQuery(query)
            # search_vector= SearchVector('title', weight='A') + SearchVector('description', weight='B') + SearchVector('slug', weight='C')
            # result= Post.published.annotate(search=search_vector, rank=SearchRank(search_vector, search_query)).filter(rank__gte=0.3).order_by('-rank')
            result1= Post.published.annotate(similarity=TrigramSimilarity('title', query)).filter(similarity__gt=0.2)
            result2= Post.published.annotate(similarity=TrigramSimilarity('description', query)).filter(similarity__gt=0.2)
            result= (result1 | result2).order_by('-similarity')
    context={
        'query':query,
        'result':result
    }
    return render(request, "blog/search.html", context)