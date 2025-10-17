from django.shortcuts import render, get_object_or_404
from django.http import FileResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from .models import *
from django.conf import settings
from datetime import datetime, timedelta
import random
import os
from .models import Students
import random, smtplib
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
import json
import subprocess
import sys
# ============================================================
# Login / Logout / Home / register 
# ============================================================

@csrf_exempt
def login(request):
    if request.session.get('username'):
        name = request.session['name']
        return render(request, 'user/HOME.html', {"name": name})
    return render(request, 'login.html')
@csrf_exempt
def CheckLogin(request):
    username = request.GET.get("uname")
    password = request.GET.get("pswrd")

    try:
        ob = Students.objects.get(gmail=username)

        # ✅ check hashed password
        if check_password(password, ob.password):
            request.session['username'] = ob.gmail
            request.session['name'] = ob.studentname
            return JsonResponse({"status": 3})  # success
        else:
            return JsonResponse({"status": 0})  # wrong password
    except Students.DoesNotExist:
        return JsonResponse({"status": 0})  # user not found
@csrf_exempt
def logout(request):
    request.session.pop('username', None)
    request.session.pop('OTP', None)
    return render(request, 'login.html')

@csrf_exempt
def home(request):
    if not request.session.get('username'):
        return render(request, 'login.html')
    name = request.session['name']
    return render(request, 'user/HOME.html', {"name": name})

@csrf_exempt
def index(request):
    return render(request, "user/index.html") 
@csrf_exempt
def register_student(request):
    if request.method == "POST":
        student = Students(
            studentname=request.POST.get("studentname"),
            gmail=request.POST.get("gmail"),
            contact_no=request.POST.get("contact_no"),
            college_name=request.POST.get("college_name"),
            address=request.POST.get("address"),
            password=request.POST.get("password"),  # auto-hashed in model.save()
            profile_pic=request.FILES.get("profile_pic"),
             # assign default group
        )
        default_group = Group.objects.get(id=1)  # or some "General" group
        student.groupid = default_group
        student.save()
        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")   # <-- "login" should be the name in urls.py

    return render(request, "registrationform.html")




otp_storage = {}  # TEMP storage (better: use DB/Cache)

@csrf_exempt
def send_otp(request):
    if request.method == "POST":
        data = json.loads(request.body)
        email = data.get("email")
        otp = str(random.randint(100000, 999999))
        otp_storage[email] = otp

        # Send OTP via email
        send_mail(
            subject="Your LogicCraft OTP",
            message=f"Your OTP is {otp}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
        )
        return JsonResponse({"success": True})

@csrf_exempt
def verify_otp(request):
    if request.method == "POST":
        data = json.loads(request.body)
        email = data.get("email")
        otp = data.get("otp")

        if otp_storage.get(email) == otp:
            return JsonResponse({"verified": True})
        else:
            return JsonResponse({"verified": False})


# ============================================================
# Tasks
# ============================================================

@csrf_exempt
def task(request):
    if not request.session.get('username'):
        return render(request, 'login.html')

    username = request.session['username']
    student = Students.objects.get(gmail=username)
    all_tasks = AllocateTask.objects.filter(Group=student.groupid).order_by('-TaskNumber')

    basic_tasks, project_tasks = [], []

    for task_obj in all_tasks:
        completion = Completion.objects.filter(allocateid=task_obj.id, gmail=student).first()
        answer, totalmark = False, None
        if completion:
            totalmark = sum(filter(None, [
                completion.mark1, completion.mark2, completion.mark3,
                completion.mark4, completion.mark5
            ]))
            answer = True

        task_data = {
            'id': task_obj.id,
            'TaskNumber': task_obj.TaskNumber,
            'complete': answer,
            'totalmark': totalmark,
        }
        if task_obj.task_type == "basic":
            basic_tasks.append(task_data)
        else:
            project_tasks.append(task_data)

    return render(request, 'user/task.html', {
        "basic_tasks": basic_tasks,
        "project_tasks": project_tasks,
    })


@csrf_exempt
def taskOne(request,number):
    # fetch Task object by id
    task = get_object_or_404(Task, id=number)
    name=getattr(Task,"Name")
    # build a dictionary for the template

    return render(request, "user/task3.html", {
        "number": number,
        "name":task.Name,
        "Desc":task.Description,
        "file": task.file,   # file is optional
        "code": "# Write your Python code here..."
    })

@csrf_exempt
def taskTwo(request):
    if request.GET:
        ID = request.GET.get("btn1")
        ob = AllocateTask.objects.get(id=ID)
        obj = Task.objects.get(id=ob.Task.id)
        return render(request, 'user/task2.html', {
            "question": obj.Name,
            "desc": obj.Description,
            "file": obj.file,
            "number": ob.TaskNumber,
            "id": ID
        })

    if request.POST:
        user_email = request.session['username']
        question_id = request.POST.get("Questionid")
        answer = request.POST.get("answer")
        fileAnswer = request.FILES.get("filee")

        allocate_obj = AllocateTask.objects.get(id=question_id)
        student = Students.objects.get(gmail=user_email)

        if fileAnswer and answer:
            Completion.objects.create(allocateid=allocate_obj, gmail=student, answer=answer, file=fileAnswer)
        elif fileAnswer:
            Completion.objects.create(allocateid=allocate_obj, gmail=student, file=fileAnswer)
        elif answer:
            Completion.objects.create(allocateid=allocate_obj, gmail=student, answer=answer)
        else:
            return home(request)

        # Send notification email
        subject = 'STUDENT SUBMIT ANSWER'
        message = f"""HI, JITHIN
STUDENT SUBMIT ANSWER

STUDENT NAME= {student.studentname}
STUDENT GROUP NO= {student.groupid.id}
COLLEGE NAME= {student.groupid.College}"""
        recipient = 'alanroyff101@gmail.com'
        try:
            send_mail(subject, message, settings.EMAIL_HOST_USER, [recipient], fail_silently=False)
        except Exception as e:
            print(e)

        return home(request)

# ============================================================
# Projects
# ============================================================

@csrf_exempt
def Project_(request):
    username = request.session['username']
    OB = Students.objects.get(gmail=username)
    data = {
        "Language": OB.groupid.Language,
        "Idea": OB.groupid.Idea,
        "project": OB.groupid.ProjectDetls
    }
    if OB.groupid.Dfd:
        data["dfd"] = OB.groupid.Dfd
    return render(request, 'user/project.html', data)

# ============================================================
# Reset Password
# ============================================================

@csrf_exempt
def resetpass(request):
    if request.method == "POST":
        step = request.POST.get("step")

        # STEP 1: Verify email and send OTP
        if step == "verify_email":
            email = request.POST.get("email", "").strip()
            if not email:
                return JsonResponse({"status": 0, "msg": "Email is required."})

            try:
                student = Students.objects.get(gmail=email)
            except Students.DoesNotExist:
                return JsonResponse({"status": 0, "msg": "Email not registered."})

            # Save student email in session
            request.session['gmail'] = student.gmail

            # Generate OTP
            otp = str(random.randint(100000, 999999))
            otp_data = {
                "value": otp,
                "expiry_time": (datetime.now() + timedelta(minutes=5)).isoformat()
            }
            request.session['otp'] = otp_data

            # Send mail
            subject = "Change Password - LogicCraft"
            message = f"""Hi {student.studentname},

You requested to change your password. 
Do not share this OTP with anyone. 

Your OTP is: {otp} (valid for 5 minutes).
"""
            try:
                send_mail(subject, message, settings.EMAIL_HOST_USER, [email], fail_silently=False)
            except Exception as e:
                return JsonResponse({"status": 0, "msg": f"Failed to send email: {str(e)}"})

            return JsonResponse({"status": 1, "msg": "OTP sent to your email."})

        # STEP 2: Verify OTP
        elif step == "otp":
            otp = request.POST.get("otp", "").strip()
            otp_data = request.session.get("otp")

            if not otp_data:
                return JsonResponse({"status": 0, "msg": "OTP session expired."})

            try:
                otp_info = otp_data if isinstance(otp_data, dict) else json.loads(otp_data)
            except Exception:
                return JsonResponse({"status": 0, "msg": "Invalid session data."})

            if datetime.fromisoformat(otp_info['expiry_time']) < datetime.now():
                return JsonResponse({"status": 0, "msg": "OTP expired."})

            if otp != otp_info['value']:
                return JsonResponse({"status": 0, "msg": "Invalid OTP."})

            # Mark OTP verified
            request.session['otp_verified'] = True
            return JsonResponse({"status": 1, "msg": "OTP verified successfully."})

        # STEP 3: Reset Password
        elif step == "reset":
            if not request.session.get("otp_verified"):
                return JsonResponse({"status": 0, "msg": "OTP not verified."})

            newpass = request.POST.get("newpass", "").strip()
            if not newpass:
                return JsonResponse({"status": 0, "msg": "New password is required."})

            gmail = request.session.get("gmail")
            if not gmail:
                return JsonResponse({"status": 0, "msg": "Session expired."})

            try:
                student = Students.objects.get(gmail=gmail)
                student.Password = newpass
                student.save()
            except Students.DoesNotExist:
                return JsonResponse({"status": 0, "msg": "User not found."})

            # Clear OTP data
            request.session.pop("otp", None)
            request.session.pop("otp_verified", None)

            return JsonResponse({"status": 1, "msg": "Password reset successful."})

        else:
            return JsonResponse({"status": 0, "msg": "Invalid step."})

    # Default GET → show reset page
    return render(request, "user/ResetPass.html")


# ============================================================
# Simple Chat API
# ============================================================

@csrf_exempt
def hai(request):
    uname = request.POST.get("name")
    if uname == "how are you":
        return JsonResponse({"msg": "fine"}, safe=False)
    return JsonResponse({}, safe=False)

# ============================================================
# File Download / Upload APIs
# ============================================================

@csrf_exempt
def download_task(request, task_id):
    if not request.session.get("username"):
        return JsonResponse({"success": False, "error": "Not logged in"}, status=403)

    task = get_object_or_404(Task, id=task_id)
    if not task.file:
        return JsonResponse({"success": False, "error": "No file found"}, status=404)

    file_path = task.file.path
    return FileResponse(open(file_path, "rb"), as_attachment=True, filename=os.path.basename(file_path))

@csrf_exempt
def upload_completion(request, allocate_id):
    if not request.session.get("username"):
        return JsonResponse({"success": False, "error": "Not logged in"}, status=403)

    if request.method == "POST" and request.FILES.get("file"):
        allocate = get_object_or_404(AllocateTask, id=allocate_id)
        student = get_object_or_404(Students, gmail=request.session["username"])

        completion, created = Completion.objects.get_or_create(
            allocateid=allocate,
            gmail=student,
            defaults={
                "file": request.FILES["file"],
                "answer": request.POST.get("answer", "Uploaded file")
            }
        )
        if not created:
            completion.file = request.FILES["file"]
            completion.answer = request.POST.get("answer", completion.answer)
            completion.save()

        return JsonResponse({"success": True, "filename": completion.file.name})

    return JsonResponse({"success": False, "error": "No file uploaded"}, status=400)

# ============================================================
# Certificates Page
# ============================================================

@csrf_exempt
def certificates(request):
    if not request.session.get("username"):
        return render(request, 'login.html')

    certs = [
        {"name": "Python Basics", "file": "python_basics.pdf"},
        {"name": "Django Web", "file": "django_web.pdf"}
    ]
    return render(request, 'user/certificates.html', {"certs": certs})

@csrf_exempt
def download_certificate(request, filename):
    if not request.session.get("username"):
        return render(request, "login.html")

    file_path = os.path.join("media/certificates/", filename)
    if os.path.exists(file_path):
        return FileResponse(open(file_path, "rb"), as_attachment=True, filename=filename)
    else:
        return render(request, "user/certificates.html", {"error": "File not found"})

#===================================================




# Task page view

# @csrf_exempt
# def task_detail(request, number):
#     task = get_object_or_404(Task, id=number)

#     return render(request, "task_detail.html", {
#         "task": task.Name,
#         "code": "# Write your Python code here..."
#     })

@csrf_exempt
def check_answer_api(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        code = data.get("code", "")
        task_id = data.get("task_id")

        try:
            # Run user code in a subprocess
            stdin_data = data.get("stdin", "")
            process = subprocess.run(
                [sys.executable, "-c", code],
                input=stdin_data,
                capture_output=True,
                text=True,
                timeout=5
            )


            output = process.stdout
            errors = process.stderr

            response = {
                "output": output.strip(),
                "errors": errors.strip(),
                "success": process.returncode == 0
            }

        except subprocess.TimeoutExpired:
            response = {
                "output": "",
                "errors": "Execution timed out.",
                "success": False
            }
        except Exception as e:
            response = {
                "output": "",
                "errors": str(e),
                "success": False
            }

        return JsonResponse(response)

    return JsonResponse({"error": "Invalid request"}, status=400)


#=============================

@csrf_exempt
def curriculum(request):
    # Dummy data for testing
    curriculum_files = [
        {
            "title": "Python Curriculum",
            "description": "Full syllabus and qustions for Python.",
            "file": "https://drive.google.com/file/d/EXAMPLE_MATH_LINK/view?usp=sharing"
        },
        {
            "title": " Java Curriculum",
            "description": "Full Topics and modules covered.",
            "file": "https://example.com/cs_curriculum.pdf"
        }
    ]
    return render(request, "user/curriculum.html", {"curriculum": curriculum_files})



# internship dummy 

@csrf_exempt
def internship_detail(request):
    """ Internship details page """
    return render(request, "Internship.html")

# About Prjects and Ideas 

@csrf_exempt
def projects_view(request, language=None):
    """Show all projects, or filter by language if provided"""
    if language:
        projects = Project.objects.filter(language__iexact=language)
    else:
        projects = Project.objects.all()
    return render(request, "ProjectsView.html", {"projects": projects, "language": language})

@csrf_exempt
def project_detail(request, pk):
    """Show details of one project"""
    project = get_object_or_404(Project, pk=pk)
    return render(request, "ProjectDetail.html", {"project": project})

@csrf_exempt
def download_file(request, pk, filetype):
    """Allow download only if user is logged in"""
    if not request.session.get("username"):
        messages.error(request, "⚠️ Only registered students can download files. Please log in.")
        return redirect("login")

    project = get_object_or_404(Project, pk=pk)
    file = project.documentation if filetype == "docs" else project.project_zip
    if not file:
        messages.error(request, "File not found.")
        return redirect("project_detail", pk=pk)

    return FileResponse(file.open("rb"), as_attachment=True)

@csrf_exempt
def submit_idea(request, pk):
    """Students submit project ideas"""
    if not request.session.get("username"):
        messages.error(request, "⚠️ Please log in to submit your idea.")
        return redirect("login")

    if request.method == "POST":
        student = Students.objects.get(gmail=request.session["username"])
        project = get_object_or_404(Project, pk=pk)
        ProjectIdea.objects.create(
            project=project,
            student=student,
            theme=request.POST.get("theme"),
            structure=request.POST.get("structure"),
            output=request.POST.get("output"),
            reference_link=request.POST.get("reference_link")
        )
        messages.success(request, "✅ Your idea was submitted successfully!")
        return redirect("project_detail", pk=pk)

# settings profile

@csrf_exempt
def profile_settings(request):
    gmail = request.session.get("username")
    if not gmail:
        return redirect("login")  # redirect if not logged in

    student = Students.objects.get(gmail=gmail)

    if request.method == "POST":
        # Update student info
        student.studentname = request.POST.get("studentname")
        student.contact_no = request.POST.get("contact_no")
        student.college_name = request.POST.get("college_name")
        student.address = request.POST.get("address")

        if request.FILES.get("profile_pic"):
            student.profile_pic = request.FILES.get("profile_pic")

        student.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("profile_settings")

    return render(request, "profile_settings.html", {"student": student})


# def user_search(request):
#     query = request.GET.get("q")
#     if query:
#         students = Students.objects.filter(gmail=query)
#     else:
#         students = Students.objects.all()

#     return render(request, "user_search.html", {"students": students, "query": query})


@csrf_exempt
def user_search(request):
    search_query = request.GET.get("search", "")
    students = []

    if search_query:  
        # Fetch the student(s) by gmail with certificates
        students = Students.objects.filter(gmail=search_query).prefetch_related("certificates")

        # For each student, fetch completed project completions
        for student in students:
            student.completed_projects = (
                ProjectCompletion.objects
                .filter(student=student, status="completed")
                .select_related("Project")   # bring project details in same query
            )

    return render(request, "user_search.html", {"students": students})
