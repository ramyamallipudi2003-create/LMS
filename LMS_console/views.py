from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse,HttpResponseRedirect
from django.contrib import messages
from .forms import CourseForm
from .models import Course,Category_Course,Sub_Category_Course,Category_Course_Title,Sub_Category_Price
import json
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

# Create your views here.

def showAllCourses(request):
    courses = Course.objects.all() # queryset , the table values get in list in tuple format|products is an variable
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(courses, 3)  # Setting total number of products in a page : 3

    try:
        courses = paginator.page(page_num)  #
    except PageNotAnInteger:
        courses = paginator.page(1)
    except EmptyPage:
        courses = paginator.page(paginator.num_pages)
    context = {
        'courses': courses
    }  # 1st products is keys and 2nd products is value
    return render(request,'showCourses.html',context)
    # return render(request,context)

def course_detail(request, id):
    course = Course.objects.get(id=id)
    return render(request, 'courseDetails.html', {'course': course})

@login_required(login_url='accounts/login')
def addCourseDetails(request):
    form=CourseForm()
    if request.method == 'POST':
        form=CourseForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('ShowCourses')
    context={
        'form':form
    }
    return render(request,'addCourse.html',context)

@login_required(login_url='accounts/login')
def updateCourseDetails(request,pk):
    course=Course.objects.get(id=pk)
    form=CourseForm(instance=course)
    if request.method=='POST':
        form=CourseForm(request.POST,request.FILES,instance=course)
        if form.is_valid():
            form.save()
            return redirect('ShowCourses')
    context={
        'form':form
    }
    return render(request,'updateCourse.html',context)

@login_required(login_url='accounts/login')
def deleteCourseDetails(request,pk):
    course=Course.objects.get(id=pk)
    course.delete()
    return redirect('ShowCourses')

def course_list(request):
    courses = Course.objects.all()
    categories_courses=Category_Course.objects.all()
    sub_categories_courses=Sub_Category_Course.objects.all()
    categories_title=Category_Course_Title.objects.all()
    sub_categories_prices=Sub_Category_Price.objects.all()
    return render(request, 'course_list.html', {
        'courses': courses,
        'categories_courses': categories_courses,
        'sub_categories_courses': sub_categories_courses,
        'categories_title': categories_title,
        'sub_categories_prices': sub_categories_prices,
    })

def course_details_json(request, course_id):
    try:
        course = get_object_or_404(Course, id=course_id)
        data = {
            'course_id': course.id,
            'course_code': course.course_code,
            'image': course.image.url if course.image else '',

            'course_title': course.category_course_title.course_title if course.category_course_title else '',

            'course_short_description': course.course_short_description,
            'course_detailed_description': course.course_detailed_description,

            'course_category': course.category_course if course.category_course else '',
            'course_sub_category': course.sub_category_course if course.sub_category_course else '',

            'course_type': course.get_course_type_display(),
            'course_level': course.get_course_level_display(),
            'course_duration': course.course_duration,
            'number_of_modules': course.number_of_modules,
            'number_of_lessons': course.number_of_lessons,
            'module_title': course.module_title,
            'lesson_title': course.lesson_title,
            'content_type': course.get_content_type_display(),
            'content_url': course.content_url,
            'content_upload': course.content_upload.url if course.content_upload else '',
            'preview_enabled': course.preview_enabled,
            'enrollment_type': course.get_enrollment_type_display(),
            'enrollment_start_date': course.enrollment_start_date.isoformat() if course.enrollment_start_date else '',
            'enrollment_end_date': course.enrollment_end_date.isoformat() if course.enrollment_end_date else '',
            'maximum_enrollments': course.maximum_enrollments,
            'access_duration': course.get_access_duration_display(),
            'prerequisite_courses': course.prerequisite_courses,
            'user_roles_allowed': course.get_user_roles_allowed_display(),

            'course_price': str(course.sub_category_price) if course.sub_category_price else '0',

            'discount_type': course.discount_type,
            'discount_value': str(course.discount_value) if course.discount_value else '0',
            'tax_applicable': course.tax_applicable,
            'certificate_available': course.certificate_available,
            'certificate_template': course.certificate_template.url if course.certificate_template else '',
            'minimum_completion_percentage': course.minimum_completion_percentage,
        }
        return JsonResponse(data)
    except Course.DoesNotExist:
        return JsonResponse({'error': 'Course not found'}, status=404)

@login_required(login_url='accounts/login')
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        try:
            # Basic Information
            course.course_code = request.POST.get('course_code')

            # course.category_course_title = request.POST.get('category_course_title')
            category_id = request.POST.get('category_course_title')
            if category_id:
                course.category_course_title = Category_Course_Title.objects.get(id=category_id)

            course.course_short_description = request.POST.get('course_short_description')
            course.course_detailed_description = request.POST.get('course_detailed_description')

            # course.category_course = request.POST.get('category_course')
            # course.sub_category_course = request.POST.get('sub_category_course')

            category_id = request.POST.get('category_course')
            if category_id:
                course.category_course = Category_Course.objects.get(id=category_id)

            category_id = request.POST.get('sub_category_course')
            if category_id:
                course.sub_category_course = Sub_Category_Course.objects.get(id=category_id)

            course.course_type = request.POST.get('course_type')
            course.course_level = request.POST.get('course_level')
            course.course_duration = request.POST.get('course_duration')

            # Module & Lesson Information
            course.number_of_modules = request.POST.get('number_of_modules') or 0
            course.number_of_lessons = request.POST.get('number_of_lessons') or 0
            course.module_title = request.POST.get('module_title')
            course.lesson_title = request.POST.get('lesson_title')
            course.content_type = request.POST.get('content_type')
            course.content_url = request.POST.get('content_url')
            course.preview_enabled = request.POST.get('preview_enabled') == 'True'

            # Enrollment Settings
            course.enrollment_type = request.POST.get('enrollment_type')
            if request.POST.get('enrollment_start_date'):
                course.enrollment_start_date = request.POST.get('enrollment_start_date')
            if request.POST.get('enrollment_end_date'):
                course.enrollment_end_date = request.POST.get('enrollment_end_date')
            course.maximum_enrollments = request.POST.get('maximum_enrollments') or None
            course.access_duration = request.POST.get('access_duration')
            course.prerequisite_courses = request.POST.get('prerequisite_courses', '')
            course.user_roles_allowed = request.POST.get('user_roles_allowed')

            # Pricing
            # course.sub_category_price = request.POST.get('sub_category_price') or 0

            category_id = request.POST.get('sub_category_price')
            if category_id:
                course.sub_category_price = Sub_Category_Price.objects.get(id=category_id)

            course.discount_type = request.POST.get('discount_type') or None
            course.discount_value = request.POST.get('discount_value') or 0
            course.tax_applicable = request.POST.get('tax_applicable') == 'True'

            # Certification
            course.certificate_available = request.POST.get('certificate_available') == 'True'
            course.minimum_completion_percentage = request.POST.get('minimum_completion_percentage') or 0

            # File uploads
            if 'image' in request.FILES:
                course.image = request.FILES['image']
            if 'content_upload' in request.FILES:
                course.content_upload = request.FILES['content_upload']
            if 'certificate_template' in request.FILES:
                course.certificate_template = request.FILES['certificate_template']

            course.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('course_list')

        except Exception as e:
            messages.error(request, f'Error updating course: {str(e)}')

    return redirect('course_list')

def delete_course1(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        try:
            course.delete()
            messages.success(request, 'Course deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting course: {str(e)}')

    return redirect('course_list')



from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Course
from .forms import CourseForm

def add_Course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course added successfully!')
            return redirect('course_list')  # Change to your course list URL name
        else:
            print("Form errors:", form.errors)
            messages.error(request, 'Please correct the errors in the form.')
            return redirect('course_list')
    return redirect('course_list')



def searchBar(request):
    if request.method == 'GET':  # get = Get => True
        query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
        if query:  # True
            courses = Course.objects.filter(category_course_title__course_title__icontains=query)  # 999 = 4 records found
            return render(request, 'searchbar.html', {"courses": courses})
        else:
            print("No courses Found to show in the Database")
            return render(request, 'searchbar.html', {})