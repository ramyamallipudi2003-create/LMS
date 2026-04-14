from django.urls import path
from .import views
urlpatterns=[
    path('',views.showAllCourses,name='ShowCourses'),
    path('course/<int:id>/', views.course_detail, name='course_detail'),
    path('addCourse/',views.addCourseDetails,name='addCourse'),
    path('updatecourse/<int:pk>/',views.updateCourseDetails,name='UpdateCourse'),
    path('deletecourse/<int:pk>/',views.deleteCourseDetails,name='DeleteCourse'),

    path('course_list/', views.course_list, name='course_list'),
    path('course-details-json/<int:course_id>/', views.course_details_json, name='course_details_json'),
    path('edit_Course/<int:course_id>/', views.edit_course, name='edit_course'),
    path('delete_course/<int:course_id>/', views.delete_course1, name='delete_course'),

    path('addCourse', views.add_Course, name='add_Course'),

    path('search/',views.searchBar,name='search'),

]