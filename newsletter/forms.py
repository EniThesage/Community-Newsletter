from django import forms
from newsletter.models import Post, Category

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'excerpt', 'cover_image', 'category', 'status', 'is_featured']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Give your newsletter a compelling title...'}),
            'content': forms.Textarea(attrs={'id': 'content-raw', 'style': 'display:none;'}),
            'excerpt': forms.HiddenInput(),
            'status': forms.RadioSelect(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select a category'
        self.fields['content'].required = False 
        self.fields['excerpt'].required = False

    def clean_content(self):
        content = self.cleaned_data.get('content', '').strip()
        if not content or content == '<br>':
            raise forms.ValidationError('Please write some content for your newsletter.')
        return content