from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms.models import BaseInlineFormSet

from .models import Article, Tag, Scope


class ScopeInlineFormset(BaseInlineFormSet):
    """
    Кастомный формсет для проверки данных во всех формах сразу.
    Позволяет проверить условие "ровно один основной раздел" для всей группы форм.
    """
    def clean(self):
        """Проверяет, что отмечен ровно один основной раздел."""
        super().clean()

        main_count = 0
        for form in self.forms:

            if not hasattr(form, 'cleaned_data') or form.cleaned_data.get('DELETE'):
                continue

            if form.cleaned_data.get('is_main'):
                main_count += 1



        if main_count != 1:
            raise ValidationError('Должен быть выбран ровно один основной раздел!')


class ScopeInline(admin.TabularInline):
    model = Scope
    extra = 1
    formset = ScopeInlineFormset


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]


admin.site.register(Tag)
