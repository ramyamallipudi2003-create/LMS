from django.db import models
from datetime import datetime

class Category_Course(models.Model):
    course_category = models.CharField(max_length=100)

    def __str__(self):
        return self.course_category


class Sub_Category_Course(models.Model):
    category_course = models.ForeignKey(Category_Course, on_delete=models.CASCADE, related_name='sub_categories_courses')
    course_sub_category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.course_sub_category


class Category_Course_Title(models.Model):
    course_title = models.CharField(max_length=300)

    def __str__(self):
        return self.course_title

class Sub_Category_Price(models.Model):
    category_title = models.ForeignKey(Category_Course_Title, on_delete=models.CASCADE, related_name='sub_categories_prices')
    course_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return str(self.course_price)

# Create your models here.
class Course(models.Model):
    image=models.ImageField(blank=True,null=True)
    course_code = models.CharField(max_length=50, unique=True)
    # course_title = models.CharField(max_length=300)
    course_short_description = models.CharField(max_length=500)
    course_detailed_description = models.TextField()

    category_course = models.ForeignKey(Category_Course, on_delete=models.CASCADE, null=True, blank=True)
    sub_category_course = models.ForeignKey(Sub_Category_Course, on_delete=models.CASCADE, null=True, blank=True)

    category_course_title = models.ForeignKey(Category_Course_Title, on_delete=models.CASCADE, null=True, blank=True)
    sub_category_price = models.ForeignKey(Sub_Category_Price, on_delete=models.CASCADE, null=True, blank=True)

    # course_category = models.CharField(max_length=100)
    # course_sub_category = models.CharField(max_length=100,blank=True,null=True)
    Course_Type_Choices = [('academic', 'Academic'),('professional', 'Professional'),('certification', 'Certification'),('skill', 'Skill'),]
    course_type = models.CharField(max_length=20,choices=Course_Type_Choices)
    Course_Level_Choices = [('beginner', 'Beginner'),('intermediate', 'Intermediate'),('advanced', 'Advanced'),]
    course_level = models.CharField(max_length=20,choices=Course_Level_Choices)
    course_duration = models.CharField(max_length=50,)
    number_of_modules = models.PositiveIntegerField(default=0)
    number_of_lessons = models.PositiveIntegerField(default=0)
    module_title = models.CharField(max_length=255,blank=True,null=True)
    lesson_title = models.CharField(max_length=255,blank=True,null=True)
    Content_Type_Choices= [('video', 'video'),('pdf', 'pdf'),('ppt', 'ppt'),('audio', 'audio'),('scorm', 'scorm'),('live session', 'live session'),]
    content_type = models.CharField(max_length=20,choices=Content_Type_Choices)
    content_url = models.URLField(blank=True,null=True)
    content_upload = models.FileField(upload_to='courses/content/',blank=True,null=True)
    preview_enabled = models.BooleanField(default=False)
    Enrollment_type_Choices = [('free', 'Free'),('paid', 'Paid'),('restricted', 'Restricted'),]
    enrollment_type = models.CharField(max_length=20,choices=Enrollment_type_Choices)
    enrollment_start_date = models.DateField(default=datetime.now)
    enrollment_end_date = models.DateField(blank=True,null=True)
    maximum_enrollments = models.PositiveIntegerField(blank=True,null=True)
    Access_Duration_choices = [('lifetime', 'Lifetime'),('fixed', 'Fixed Period'),]
    access_duration = models.CharField(max_length=20,choices=Access_Duration_choices)
    prerequisite_courses = models.CharField(max_length=255,blank=True,null=True)
    User_role_Choices = [('student', 'Student'),('employee', 'Employee'),('partner', 'Partner'),]
    user_roles_allowed = models.CharField(max_length=100,choices=User_role_Choices)
    # course_price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    Discount_Type_Choices = [('flat', 'Flat'),('percentage', 'Percentage'),]
    discount_type = models.CharField(max_length=20,choices=Discount_Type_Choices,blank=True,null=True)
    discount_value = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    tax_applicable = models.BooleanField(default=False)
    certificate_available = models.BooleanField(default=False)
    certificate_template = models.FileField(upload_to='courses/certificates/',blank=True,null=True)
    minimum_completion_percentage = models.PositiveIntegerField(default=0,)
    def __str__(self):
        return self.category_course_title