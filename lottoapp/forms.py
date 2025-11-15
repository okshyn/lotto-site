# lottoapp/forms.py
from django import forms

class LottoPurchaseForm(forms.Form):
    PURCHASE_TYPE_CHOICES = (
        ('AUTO', '자동'),
        ('MANUAL', '수동'),
    )

    purchase_type = forms.ChoiceField(
        choices=PURCHASE_TYPE_CHOICES,
        widget=forms.RadioSelect,
        initial='AUTO',
        label='구매 방식'
    )

    n1 = forms.IntegerField(label='번호 1', min_value=1, max_value=45, required=False)
    n2 = forms.IntegerField(label='번호 2', min_value=1, max_value=45, required=False)
    n3 = forms.IntegerField(label='번호 3', min_value=1, max_value=45, required=False)
    n4 = forms.IntegerField(label='번호 4', min_value=1, max_value=45, required=False)
    n5 = forms.IntegerField(label='번호 5', min_value=1, max_value=45, required=False)
    n6 = forms.IntegerField(label='번호 6', min_value=1, max_value=45, required=False)

    def clean(self):
        cleaned = super().clean()
        purchase_type = cleaned.get('purchase_type')
        nums = [cleaned.get(f'n{i}') for i in range(1, 7)]

        if purchase_type == 'MANUAL':
            if any(n is None for n in nums):
                raise forms.ValidationError('수동 구매 시 6개의 번호를 모두 입력해야 합니다.')

            if len(set(nums)) != 6:
                raise forms.ValidationError('번호는 서로 다른 6개여야 합니다.')

        return cleaned
