from django.shortcuts import render, get_object_or_404
from .models.course import Course
from django.db.models import Q
from django.core.paginator import Paginator

# Create your views here.
def course_list(request):
    courses = Course.objects.all()
    query = request.GET.get("q")
    if query:
        #puedes usar operadores logicos con Q
        courses = courses.filter(
            Q(title__icontains=query) | Q(owner__first_name__icontains=query)#debe de contener la palabra que busca el usuario
        )

    paginator = Paginator(courses, 8)
    page_number = request.GET.get("page")
    courses_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()#obtener y copiar los parametros de la url
    if "page" in query_params:
        query_params.pop("page")
    query_string = query_params.urlencode()

    return render(request, "courses/courses.html", {
        'courses_obj': courses_obj,
        'query': query,
        'query_string': query_string
    })

def course_detail(request,slug):
    course = get_object_or_404(Course, slug=slug)
    modules = course.modules.prefetch_related('contents')
    total_contents = sum(module.contents.count() for module in modules )

    return render(request, "courses/course_detail.html", {
        "course": course,
        'modules': modules,
        'total_contents': total_contents
    })

def course_lessons(request, slug):
    course = get_object_or_404(Course, slug=slug)
    course_title = course.title
    modules = course.modules.prefetch_related('contents') #course.modules existe gracias al related_name en Module: course = models.ForeignKey(Course, related_name="modules", ...)
    
    return render(request, "courses/course_lessons.html", {
        'course_title': course_title,
        'modules': modules
    })