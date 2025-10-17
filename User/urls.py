from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.index, name='index'),  # now homepage goes to index
    path('login/', views.login, name='login'),  # give login its own path
    path('home/', views.home, name='home'),
    path('task/', views.task, name='task'),
    path('CheckLogin/', views.CheckLogin, name='CheckLogin'),
    path('taskOne/<int:number>/', views.taskOne, name='taskOne'),
    path('taskTwo/', views.taskTwo, name='taskTwo'),
    path('logout/', views.logout, name='logout'),
    path('Project/', views.Project_, name='Project'),
    path('resetpass/', views.resetpass, name='resetpass'),
    path("register/", views.register_student, name="register"),
    path("send-otp/", views.send_otp, name="send_otp"),
    path("verify-otp/", views.verify_otp, name="verify_otp"),

    # for mobile app
    path('hai/', views.hai, name='hai'),
    path("download-task/<int:task_id>/", views.download_task, name="download_task"),
    path("upload-completion/<int:allocate_id>/", views.upload_completion, name="upload_completion"),
    
    # Certificates
    path('certificates/', views.certificates, name='certificates'),
    path('download-certificate/<str:filename>/', views.download_certificate, name='download_certificate'),
    # path("task/<int:number>/", views.task_detail, name="task_detail"),
    path("check-answer/", views.check_answer_api, name="check_answer_api"),
    path("curriculum/", views.curriculum, name="curriculum"),

    #projects & Idea
    path("projects/", views.projects_view, name="projects_all"),
    path("projects/<str:language>/", views.projects_view, name="projects_view"),
    path("project/<int:pk>/", views.project_detail, name="project_detail"),
    path("project/<int:pk>/download/<str:filetype>/", views.download_file, name="download_file"),
    path("project/<int:pk>/submit-idea/", views.submit_idea, name="submit_idea"),
    # internship dummy
    path("internship/", views.internship_detail, name="internship_detail"),
    # profile setting
    path("profile-settings/", views.profile_settings, name="profile_settings"),
    # for searching certificate
    path("search/", views.user_search, name="user_search"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)