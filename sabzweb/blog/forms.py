from django import forms
from django_jalali.forms import jDateField, jDateTimeField, jDateInput, jDateTimeInput
from .models import *

class TicketForm(forms.Form):
    SUBJECT_CHOICES = (
        ('پیشنهاد','پیشنهاد'),
        ('انتقاد','انتقاد'),
        ('گزارش','گزارش'),
    )
    message = forms.CharField(widget= forms.Textarea, max_length= 250, required= True) 
    name = forms.CharField(max_length= 250, required= True, widget= forms.TextInput(attrs={'placeholder':'name'}))
    email = forms.EmailField()
    phone = forms.CharField(max_length= 11, required= True,)
    subject = forms.ChoiceField(choices= SUBJECT_CHOICES)   
    
    
    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        if phone:
            # if phone.isnumeric() and phone.startswith("091"):
            #     return phone
            if not phone.isnumeric():
                raise forms.ValidationError("تلفن همراه بایستی عدد باشد")
            elif not phone.startswith("091"):
                raise forms.ValidationError("فرمت تلفن همراه شما اشتباه هست")
            else:
                return phone
            
class CommentForm(forms.ModelForm):
    def clean_name(self):
        name = self.cleaned_data["name"]
        if name:
            if len(name)<3:
                raise forms.ValidationError("your name is not correct")
        else:
            return name
    class Meta:
        model = Comment
        fields = ['name', 'body']  
        widgets = {
            'name':forms.TextInput(attrs={
                'placeholder':'نام',
                }),
            'body':forms.TextInput(attrs={
                'placeholder':'محتوا متن',
                })
        }
        

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['author', 'title', 'description', 'slug', 'publish', 'status', 'reading_time']
        widgets = {
            'author': forms.Select(attrs={'class':'form-control', 'placeholder':'نویسنده'}),
            'title': forms.TextInput(attrs={'class':'form-control', 'placeholder':'عنوان'}),
            'description': forms.Textarea(attrs={'class':'form-control', 'placeholder':'توضیحات'}),
            'slug': forms.TextInput(attrs={'class':'form-control', 'placeholder':'اسلاگ'}),
            'publish': forms.DateTimeInput(attrs={'class':'form-control', 'placeholder':'زمان انتشار'}),
            'status': forms.Select(attrs={'class':'form-control', 'placeholder':' وضعیت'}),
            'reading_time': forms.NumberInput(attrs={'class':'form-control', 'placeholder':' زمان مطالعه'})
        }
    def clean_author(self):
        author = self.cleaned_data.get("author")
        if not author:
            raise forms.ValidationError("your author is not exist")
        else:
            return author
        
        
class SearchForm(forms.Form):
    query= forms.CharField()  
        