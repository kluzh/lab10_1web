from django import forms
from .models import Comment
from .models import Blog    
class FeedbackForm(forms.Form):
    # 1. Поле ввода (текстовое) с ограничением длины
    name = forms.CharField(
        label="Ваше имя", 
        max_length=50, 
        min_length=2,
        required=True
    )
    
    # 2. Радиокнопки для выбора общей оценки (числовое поле с ограничениями)
    rating = forms.IntegerField(
        label="Оцените сайт от 1 до 10", 
        min_value=1, 
        max_value=10,
        widget=forms.RadioSelect(choices=[(i, str(i)) for i in range(1, 11)])
    )
    
    # 3. Флажки (множественный выбор)
    liked_sections = forms.MultipleChoiceField(
        label="Что вам понравилось больше всего?",
        choices=[
            ('design', 'Дизайн'),
            ('content', 'Полезная информация'),
            ('navigation', 'Удобная навигация'),
            ('speed', 'Скорость работы')
        ],
        widget=forms.CheckboxSelectMultiple,
        required=False  # Необязательное поле
    )
    
    # 4. Выпадающий список
    device = forms.ChoiceField(
        label="С какого устройства вы зашли?",
        choices=[
            ('pc', 'Компьютер / Ноутбук'),
            ('tablet', 'Планшет'),
            ('phone', 'Смартфон')
        ],
        required=True
    )
    
    # 5. Блок ввода текста (многострочное поле)
    wishes = forms.CharField(
        label="Ваши пожелания и отзыв",
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Напишите здесь...'}),
        max_length=500,
        required=False  # Необязательное поле
    )
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Напишите ваш комментарий...'}),
        }
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'short_content', 'full_content', 'image')
        labels = {
            'title': 'Заголовок',
            'short_content': 'Краткое содержание',
            'full_content': 'Полное содержание',
            'image': 'Картинка статьи',
        }
        widgets = {
            'full_content': forms.Textarea(attrs={'rows': 5}),
        }