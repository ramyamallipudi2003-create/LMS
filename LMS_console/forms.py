from django import forms
from .models import Course,Category_Course,Sub_Category_Course,Category_Course_Title,Sub_Category_Price

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category_Course
        fields = '__all__'
        widgets = {
            'course_category': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category_Course
        fields = '__all__'
        widgets = {
            'category_course': forms.Select(attrs={'class':'form-control'}),
            'course_sub_category': forms.TextInput(attrs={'class':'form-control'})
        }

class CategoryForm1(forms.ModelForm):
    class Meta:
        model = Category_Course_Title
        fields = '__all__'
        widgets = {
            'category_course_title': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm1(forms.ModelForm):
    class Meta:
        model = Sub_Category_Price
        fields = '__all__'
        widgets = {
            'category_course_title': forms.Select(attrs={'class':'form-control'}),
            'course_price': forms.TextInput(attrs={'class':'form-control'})
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        # fields=['image','course_title','lesson_title','course_price',]
        fields='__all__'
        widgets={
            'image':forms.FileInput(attrs={'class':'form-control'}),
            # 'course_title':forms.TextInput(attrs={'class':'form-control'}),
            'lesson_title':forms.TextInput(attrs={'class':'form-control'}),
            # 'course_price':forms.NumberInput(attrs={'class':'form-control'}),
        }