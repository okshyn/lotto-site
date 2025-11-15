from django.contrib import admin
from .models import LottoRound, LottoTicket
import random

@admin.action(description="선택한 회차 자동 추첨하기")
def draw_numbers(modeladmin, request, queryset):
    for round_obj in queryset:

        if any([
            round_obj.win_n1,
            round_obj.win_n2,
            round_obj.win_n3,
            round_obj.win_n4,
            round_obj.win_n5,
            round_obj.win_n6,
            round_obj.bonus,
        ]):
            continue

        nums = random.sample(range(1, 46), 7)
        n1, n2, n3, n4, n5, n6, bonus = nums

        round_obj.win_n1 = n1
        round_obj.win_n2 = n2
        round_obj.win_n3 = n3
        round_obj.win_n4 = n4
        round_obj.win_n5 = n5
        round_obj.win_n6 = n6
        round_obj.bonus = bonus
        round_obj.save()

@admin.action(description="결과 공개 및 당첨자 계산")
def publish_results(modeladmin, request, queryset):
    for round_obj in queryset:
        if round_obj.is_drawn:
            continue

        if not all([
            round_obj.win_n1,
            round_obj.win_n2,
            round_obj.win_n3,
            round_obj.win_n4,
            round_obj.win_n5,
            round_obj.win_n6,
            round_obj.bonus,
        ]):
            continue

        round_obj.is_drawn = True
        round_obj.save()

        tickets = LottoTicket.objects.filter(lotto_round=round_obj)
        for t in tickets:
            t.evaluate_result()

@admin.register(LottoRound)
class LottoRoundAdmin(admin.ModelAdmin):
    list_display = (
        'round_no', 'draw_date', 'is_drawn',
        'win_n1', 'win_n2', 'win_n3', 'win_n4', 'win_n5', 'win_n6', 'bonus',
    )
    list_filter = ('is_drawn',)
    actions = [draw_numbers, publish_results]

@admin.register(LottoTicket)
class LottoTicketAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'user', 'lotto_round', 'purchase_type',
        'n1', 'n2', 'n3', 'n4', 'n5', 'n6',
        'rank', 'created_at',
    )
    list_filter = ('purchase_type', 'rank', 'lotto_round')