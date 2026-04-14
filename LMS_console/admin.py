from django.contrib import admin

# Register your models here.
from .models import Course,Category_Course,Sub_Category_Course,Category_Course_Title,Sub_Category_Price
from .import models

class CourseAdmin(admin.ModelAdmin):
    list_display=('category_course_title','lesson_title','sub_category_price','certificate_available')
    list_filter = ('lesson_title',)
    search_filter=('category_course_title','lesson_title',)
    list_display_links = ('category_course_title','lesson_title',)
    list_editable = ('certificate_available',)
    # exclude=('course_level',)
    ordering=('sub_category_price',)
admin.site.register(Course,CourseAdmin)
admin.site.register(Category_Course)
admin.site.register(Sub_Category_Course)
admin.site.register(Category_Course_Title)
admin.site.register(Sub_Category_Price)