from django.conf import settings
from User.models import Students

def profile_picture(request):
    student = None
    gmail = request.session.get("username")  # 🔹 get from session

    if gmail:
        try:
            student = Students.objects.get(gmail=gmail)
        except Students.DoesNotExist:
            student = None

    if student and student.profile_pic:
        return {"profile_picture_url": student.profile_pic.url}

    # fallback to default image
    return {"profile_picture_url": settings.STATIC_URL + "img/3 (1).png"}
