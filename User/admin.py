from django.conf import settings
from django.contrib import admin
from .models import *
from django.core.mail import send_mail
# Register your models here.


#admin.site.register(Group)
#admin.site.register(Students)
#admin.site.register(Task)
#admin.site.register(AllocateTask)
#admin.site.register(Completion)


class StudentsAdmin(admin.ModelAdmin):
    list_display = ("studentname", "gmail", "college_name", "groupid_id")
    search_fields = ("studentname", "gmail", "college_name")
    list_filter = ('status', 'college_name', 'groupid_id', 'created_at') 



    def college(self,obj):
        ob=Group.objects.get(id=obj.groupid.id)
        return ob.College
    def save_model(self, request, obj, form, change):
        # Perform the default save operation
        super().save_model(request, obj, form, change)

#         # Now, print the details of the newly added item to the server window
#         subject = "Registered  Successfully "
#         message="""Hi, """+obj.studentname+"""
# This is from LogicCrafts. Your account is activated successfully .
# your userid :- """+obj.gmail+"""
# your password :- """+obj.Password+"""
# after your first login you can can change your password
# Thankyou , Have A Nice Day
# LogicCraft"""
#         recipient = obj.gmail
#         try:
#             send_mail(subject, message, settings.EMAIL_HOST_USER, [recipient], fail_silently=False)
#             print("send")
#         except Exception as e:
#             print(e)


class GroupAdmin(admin.ModelAdmin):
    list_display = ("id", "College","Language","students","Course","ProjectDetls","Dfd")
    search_fields = ("id", "College","Language","Course")

    readonly_fields = ("id",)
    def students(self,obj):
        ob=Students.objects.filter(groupid=obj)
        studlist=""
        for i in ob:
            studlist=studlist+str(i.studentname)+" , "

        return studlist


class AllocateTaskAdmin(admin.ModelAdmin):
    list_display = ("id", "Task","students")
    search_fields = ["id", "Task__Name"]
    readonly_fields = ("id",)
    def students(self,obj):
        ob=Students.objects.filter(groupid=obj.Group)
        studlist=""
        for i in ob:
            studlist=studlist+str(i.studentname)+" , "

        return studlist


    def save_model(self, request, obj, form, change):
        # Check if the item is being edited
            # This is an existing item being edited
        original_obj = Students.objects.filter(groupid=obj.Group)
        super().save_model(request, obj, form, change)

        for i in original_obj:


            subject = "A new task is added to your profile."
            message="""Hi,
            This is from LogicCrafts.A new task is allocated by the  trainer . Please check your profile and complete your task

                                            Thankyou , Have A Nice Day
                                                                            LogicCraft"""
            recipient = i.gmail
            try:
                send_mail(subject, message, settings.EMAIL_HOST_USER, [recipient], fail_silently=False)
                print("send")
            except Exception as e:
                print(e)





class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ("id",)
    list_display = ("id", "Name")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "created_at")
    search_fields = ("title", "language")

class AdminCompletion(admin.ModelAdmin):
    list_display = ("gmail", "allocateid", "mark",)
    search_fields = ["gmail", "allocateid"]   
    readonly_fields = ("gmail", "allocateid", "file")
    list_filter = ["gmail", "allocateid"]    

    def mark(self,obj):
        if obj.mark1!=None:
            total=int(obj.mark1)+int(obj.mark2)+int(obj.mark3)+int(obj.mark4)+int(obj.mark5)
            return str(total)
        else:
            return "Not Valuvated"

    def save_model(self, request, obj, form, change):
        # Check if the item is being edited
        if change:
            # This is an existing item being edited
            original_obj = Students.objects.get(gmail=obj.gmail.gmail)
            super().save_model(request, obj, form, change)



            subject = "Your Answer is viewed by trainer"
            message="""Hi,
            This is from LogicCrafts. Your answer is viewed by trainer pls check your marks and comment by trainer .

                                            Thankyou , Have A Nice Day
                                                                            LogicCraft"""
            recipient = original_obj.gmail
            try:
                send_mail(subject, message, settings.EMAIL_HOST_USER, [recipient], fail_silently=False)
                print("send")
            except Exception as e:
                print(e)



@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("student", "status", "name","certificate_file")
    search_fields = ("project__title", "status")
    list_filter = ("status", "student")

class CertificateInline(admin.TabularInline):  # or StackedInline
    model = Certificate
    extra = 1  # number of empty forms

@admin.register(ProjectCompletion)
class ProjectCompletionAdmin(admin.ModelAdmin):
    list_display = ("student", "Project", "status")
    list_filter = ("status", "Project")
    search_fields = ("student__studentname", "Project__title")



admin.site.register(Students, StudentsAdmin)
admin.site.register(Group, GroupAdmin)
admin.site.register(Task, TaskAdmin)
admin.site.register(AllocateTask, AllocateTaskAdmin)
admin.site.register(Completion, AdminCompletion)