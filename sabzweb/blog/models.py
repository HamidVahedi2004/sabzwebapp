from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django_jalali.db import models as jmodels
from django.urls import reverse
from django_resized import ResizedImageField

# Prsonal_Manger
class PublishManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status = Post.Status.PUBLISHED)
    

# Create your models here.
class Post(models.Model):
    # Enumeration tupes
    class Status(models.TextChoices):
        DRAFT = 'DR', 'Draft'
        PUBLISHED = 'PB', 'Published'
        REJECTED = 'RJ', 'Rejected'
        
    # relation
    author = models.ForeignKey(User, on_delete= models.CASCADE, related_name='user_posts', verbose_name= "نویسنده")
    # title
    title = models.CharField(max_length=50, verbose_name="عنوان")
    description = models.TextField(verbose_name="توضیحات")
    # برای ساخت ای پی ها که از فاصله و نماد ها استفاده نمی کند
    slug = models.SlugField(unique= True, max_length=200, verbose_name="اسلاگ")
    # زمان انتشار ان را نشان می دهد
    publish = jmodels.jDateTimeField(default= timezone.now, verbose_name="تاریخ انتشار")
    # زمان ساخت ان را نشان می دهدو فقط یکبار زمان میگیرد و تغییری نمی کند
    create = jmodels.jDateTimeField(auto_now_add= True)
    # بعد از هر بروزرسانی تاریخ حدید را نمایش می دهد
    updated = jmodels.jDateTimeField(auto_now= True)
    # for use from enumeration 
    status = models.CharField(max_length= 2, choices= Status.choices, default= Status.DRAFT, verbose_name="وضعیت")
    reading_time = models.PositiveIntegerField(verbose_name="زمان مطالعه")
    
    objects = jmodels.jManager()
    published = PublishManager()
    

    
    # یعنی مرتب سازی بر اساس زمان انتشار باشد و معکوس ان یعنی جدید ها بالاتر نشان داده شود و اکر (-) نذاریم برا اساس قدیمی ها مرتب سازی می کند
    class Meta:
        ordering = ['-publish']
        indexes = [
            models.Index(fields= ['-publish'])
        ]
        # verbose_name = "پست"
        verbose_name_plural = "پست ها"
        
        
    
    def __str__(self):
        return self.title    
    
    
    def get_absolute_url(self):
        return reverse("blog:Post_detail", args= [self.id])
 
class Ticket(models.Model):
    message = models.TextField(max_length= 250, verbose_name= "پیام") 
    name = models.CharField(max_length= 250, verbose_name= "نام")
    email = models.EmailField(max_length= 250, verbose_name= "ایمیل")
    phone = models.CharField(max_length= 11, verbose_name= "شماره تماس")
    subject = models.CharField(max_length= 250, verbose_name= "موضوع") 
    
    class Meta:
        verbose_name = "تیکت"
        verbose_name_plural = "تیکت ها"
    
    def __str__(self):
        return self.subject     
    
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments", verbose_name="پست") 
    name = models.CharField(max_length= 250, verbose_name= "نام")
    body = models.TextField(max_length="250", verbose_name= "متن کامنت")
    create = jmodels.jDateTimeField(auto_now_add= True, verbose_name= "تاریخ ایجاد")   
    updated = jmodels.jDateTimeField(auto_now= True, verbose_name= "تاریخ بروزرسانی")
    active = models.BooleanField(default=False, verbose_name= "وضغیت")
    

        
    class Meta:
        ordering = ['-create']
        indexes = [
            models.Index(fields= ['-create'])
        ]
        # verbose_name = "پست"
        verbose_name_plural = "کامنت ها"
        
        
    
    def __str__(self):
        return f"{self.name}: {self.post}"
    
    
class Image(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="images", verbose_name="پست") 
    image_field= ResizedImageField(size=[500, 500], quality=100, crop=['middle', 'center'], upload_to="post_images/",)
    title = models.CharField(max_length=50, verbose_name="عنوان", null=True, blank=True)
    description = models.TextField(verbose_name="توضیحات", null=True, blank=True)
    create = jmodels.jDateTimeField(auto_now_add= True)
    
    class Meta:
        ordering = ['-create']
        indexes = [
            models.Index(fields= ['-create'])
        ]
        verbose_name = "تصویر"
        verbose_name_plural = "تصویر ها"
    
    def __str__(self):
        return self.title if self.title else "None"