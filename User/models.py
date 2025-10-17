from django.db import models
from django.contrib.auth.hashers import make_password
# Create your models here.

class Group(models.Model):
    id=models.AutoField(primary_key=True)
    Language=models.CharField(max_length=30)
    Idea=models.CharField(max_length=100)
    College=models.CharField(max_length=30)
    Course=models.CharField(max_length=30)
    ProjectDetls=models.FileField(upload_to ='uploads/project', blank=True)
    Dfd=models.FileField(upload_to ='uploads/dfd', blank=True)


    def __str__(self):
        return str(self.id)



class Students(models.Model):
    studentname = models.CharField(max_length=100,blank=True, null=True)
    gmail = models.EmailField(primary_key=True, unique=True) 
    contact_no = models.CharField(max_length=15,blank=True, null=True)
    college_name = models.CharField(max_length=150,blank=True, null=True)
    address = models.TextField(max_length=250,blank=True, null=True )
    status=models.IntegerField(default=0)
    password = models.CharField(max_length=255,blank=True, null=True)
    profile_pic = models.ImageField(upload_to="User/uploads/img/", blank=True, null=True)
    groupid = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True,blank=True, null=True)
 
    def save(self, *args, **kwargs):
        # Ensure passwords are always hashed before saving
        if not self.password.startswith("pbkdf2_"):  
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.studentname


class Task(models.Model):
    id=models.AutoField(primary_key=True)
    Name=models.TextField(max_length=100)
    Description=models.TextField(max_length=2000)
    file=models.FileField(upload_to ='uploads/task', blank=True)
    def __str__(self):
        return str(self.Name)



class AllocateTask(models.Model):
    id = models.AutoField(primary_key=True)
    Group = models.ForeignKey(Group, on_delete=models.CASCADE)
    Task = models.ForeignKey(Task, on_delete=models.CASCADE)
    TaskNumber = models.IntegerField()
    
    # new field to separate tasks
    task_type = models.CharField(
        max_length=20,
        choices=[("basic", "Basic Task"), ("project", "Project Task")],
        default="basic"
    )

    def __str__(self):
        return f"Task {self.TaskNumber} ({self.task_type}) - Group {self.Group.id}"


class Completion(models.Model):
    allocateid=models.ForeignKey(AllocateTask,on_delete=models.CASCADE)
    gmail=models.ForeignKey(Students,on_delete=models.CASCADE)
    answer=models.TextField(max_length=10000,default="None",null=True, blank=True)
    file=models.FileField(upload_to ='uploads/completion', blank=True)
    Feedback=models.TextField(max_length=1000,null=True, blank=True)
    mark1=models.IntegerField(null=True, blank=True)
    mark2=models.IntegerField(null=True, blank=True)
    mark3=models.IntegerField(null=True, blank=True)
    mark4=models.IntegerField(null=True, blank=True)
    mark5=models.IntegerField(null=True, blank=True)
    def __str__(self):
        return str(self.gmail)
    

# For projects 
class Project(models.Model):
    id = models.IntegerField(primary_key=True, unique=True) 
    language = models.CharField(max_length=50)   # e.g. "Python", "Java"
    title = models.CharField(max_length=200)
    description = models.TextField()
    documentation = models.FileField(upload_to="uploads/docs/", blank=True, null=True)
    project_zip = models.FileField(upload_to="uploads/code/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.language} - {self.title}"

# For user idea
class ProjectIdea(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    student = models.ForeignKey("Students", on_delete=models.CASCADE)
    theme = models.TextField()
    structure = models.TextField()
    output = models.TextField()
    reference_link = models.URLField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Idea by {self.student.studentname} for {self.project.title}"

# for taskss
class TaskSubmission(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE)  # link to your Students table
    task = models.ForeignKey(Task, on_delete=models.CASCADE)         # link to your Task table
    code = models.TextField()                                       # student's submitted code
    output = models.TextField(blank=True, null=True)                # execution output
    errors = models.TextField(blank=True, null=True)                # execution errors if any
    admin_comment = models.TextField(blank=True, null=True)         # trainer/admin remark
    submitted_at = models.DateTimeField(auto_now_add=True)          # submission timestamp

    def __str__(self):
        return f"{self.student.studentname} - Task {self.task.id}"
class Certificate(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE, related_name="certificates")
    name = models.CharField(max_length=200, default="Internship Certificate")
    status = models.CharField(max_length=100, choices=[("pending","Pending"),("completed","Completed")], default="pending")
    certificate_file = models.FileField(upload_to="User/uploads/completion/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.student.studentname}"

class ProjectCompletion(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE, related_name="documentations")
    Doc_file = models.FileField(upload_to="User/uploads/Documentation/", blank=True, null=True)
    Project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="project_completions")
    status = models.CharField(max_length=100, choices=[("pending", "Pending"), ("completed", "Completed")], default="pending")

    def __str__(self):
        return f"{self.student.studentname} - {self.Project.title} ({self.status})"
