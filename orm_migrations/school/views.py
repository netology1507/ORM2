from django.shortcuts import render

from .models import Student


def students_list(request):
    template = 'school/students_list.html'

    students_queryset = Student.objects.all().order_by('group')

    context = {
        'object_list': students_queryset
    }

    return render(request, template, context)
