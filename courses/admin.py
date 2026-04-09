from django.contrib import admin
from .models import Course, Lesson

# Настройка отображения уроков внутри страницы курса
class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1  # Количество пустых строк для новых уроков

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    # Указываем, какие колонки показывать в списке курсов
    list_display = ['title', 'created_at']
    # Добавляем уроки прямо в интерфейс курса
    inlines = [LessonInline]

# Регистрацию admin.site.register(Course) УДАЛЯЕМ, так как мы использовали декоратор @admin.register выше
# Уроки отдельно тоже можно зарегистрировать, если хочешь редактировать их вне курсов:
@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course']