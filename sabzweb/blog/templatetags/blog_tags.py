from django import template
from ..models import *
from django.db.models import Count,F
from markdown import markdown
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag()
def total_posts():
    return Post.published.count()

@register.simple_tag()
def total_comments():
    return Comment.objects.filter(active= True).count()

@register.simple_tag()
def last_post():
    return Post.published.last()

@register.simple_tag
def most_populer_post(count=4):
    return Post.published.annotate(count_comment= Count('comments')).order_by('-count_comment')[:count]

@register.inclusion_tag("partials/latest_posts.html")
def latest_posts(count=3):
    l_posts = Post.published.order_by('-publish')[:count]
    context= {
        'l_posts': l_posts
    }
    return context
@register.inclusion_tag("partials/Hamid_comment.html")
def post_hamid():
    H_post = Post.published.filter(author__username='Hamidreza')
    context= {
        'H_post':H_post
    }
    return context


@register.inclusion_tag("partials/Mani_comment.html")
def post_mani():
    M_post = Post.published.filter(author__username='Mani')
    context= {
        'M_post':M_post
    }
    return context


@register.filter(name="markdown")
def to_markdowm(text):
    return mark_safe(markdown(text))


@register.simple_tag
def top_auhtor():
    top = Post.objects.annotate(BestAuthor=F('author__username')).values('BestAuthor').annotate(total_posts=Count('id')).order_by('-total_posts').first()
    return top


@register.simple_tag
def censor(text, word):
    return text.replace(word, '*' * len(word))