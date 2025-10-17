from django.shortcuts import render

def student_list(request):
    students = [
        {'name': 'shibin', 'grade': 85, 'passed': True},
        {'name': 'james', 'grade': 60, 'passed': True},
        {'name': 'Charlie', 'grade': 45, 'passed': False},
    ]
    return render(request, 'student_list.html', {'students': students})


# Create your views here.
