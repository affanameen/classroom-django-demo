from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta
from .models import Student

# Create your views here.
def student_list(request):
    qs = Student.objects.all()
    return render(request, "classroom/student_list.html", {
        "students": qs,
        "count": qs.count(),
        "is_empty" : not qs.exists(),
    })

def recent_students(request):
    days = 7  # or change this to 3, etc.
    cutoff_date = timezone.now().date() - timedelta(days=days)
    qs = Student.objects.filter(join_date__gte=cutoff_date)

    return render(request, "classroom/recent_students.html", {
        "students": qs,
        "count": qs.count(),
        "is_empty": not qs.exists(),
        "days": days,
    })