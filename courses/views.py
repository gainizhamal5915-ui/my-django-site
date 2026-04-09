from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Lesson, Enrollment, LessonProgress
from django.contrib.auth.decorators import login_required


# Список всех курсов
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/list.html', {'courses': courses})


# Детальная страница курса
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    is_enrolled = False
    progress_percent = 0

    if request.user.is_authenticated:
        # Проверяем, записан ли юзер на курс
        is_enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()

        # Считаем прогресс
        total_lessons = course.lessons.count()
        if total_lessons > 0:
            completed_count = LessonProgress.objects.filter(
                user=request.user,
                lesson__course=course,
                is_completed=True
            ).count()
            progress_percent = int((completed_count / total_lessons) * 100)

    return render(request, 'courses/detail.html', {
        'course': course,
        'is_enrolled': is_enrolled,
        'progress_percent': progress_percent
    })


# Страница урока
@login_required
def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)

    # Отмечаем урок как пройденный при открытии (для теста прогресса)
    LessonProgress.objects.get_or_create(user=request.user, lesson=lesson, is_completed=True)

    return render(request, 'courses/lesson_detail.html', {'lesson': lesson})


# Логика записи на курс
@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect('course_detail', course_id=course.id)