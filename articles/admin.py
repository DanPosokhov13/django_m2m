from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Scope, Tag

@admin.register(Tag)
class TagsAdmin(admin.ModelAdmin):
    pass

class RelationshipInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()
        
        main_tags_count = 0
        
        for form in self.forms:
            # Пропускаем пустые и удаляемые формы
            if form.cleaned_data.get('DELETE', False):
                continue
                
            if form.cleaned_data.get('is_main', False):
                main_tags_count += 1
        
        # Проверяем что основной тег только один
        if main_tags_count == 0:
            raise ValidationError('Укажите основной тег')
        elif main_tags_count > 1:
            raise ValidationError('Основной тег может быть только один')


class RelationshipInline(admin.TabularInline):
    model = Scope
    formset = RelationshipInlineFormset


@admin.register(Article)
class ObjectAdmin(admin.ModelAdmin):
    inlines = [RelationshipInline]