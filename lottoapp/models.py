from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

NUMBER_VALIDATOR = [
    MinValueValidator(1),
    MaxValueValidator(45),
]

class LottoRound(models.Model):
    round_no = models.IntegerField(unique=True)
    draw_date = models.DateField()
    is_drawn = models.BooleanField(default=False)

    win_n1 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    win_n2 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    win_n3 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    win_n4 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    win_n5 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    win_n6 = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)
    bonus   = models.IntegerField(null=True, blank=True, validators=NUMBER_VALIDATOR)

    def __str__(self):
        return f"{self.round_no}회차"

class LottoTicket(models.Model):
    PURCHASE_TYPE_CHOICES = (
        ('MANUAL', '수동'),
        ('AUTO',   '자동'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lotto_round = models.ForeignKey(LottoRound, on_delete=models.CASCADE)
    purchase_type = models.CharField(max_length=10, choices=PURCHASE_TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    n1 = models.IntegerField(validators=NUMBER_VALIDATOR)
    n2 = models.IntegerField(validators=NUMBER_VALIDATOR)
    n3 = models.IntegerField(validators=NUMBER_VALIDATOR)
    n4 = models.IntegerField(validators=NUMBER_VALIDATOR)
    n5 = models.IntegerField(validators=NUMBER_VALIDATOR)
    n6 = models.IntegerField(validators=NUMBER_VALIDATOR)

    matched_count = models.IntegerField(null=True, blank=True)
    is_bonus_matched = models.BooleanField(null=True, blank=True)
    rank = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.lotto_round.round_no}회 - {self.user.username} 티켓({self.id})"


    def evaluate_result(self):
        round_obj = self.lotto_round

        if not round_obj.is_drawn:
            return

        ticket_nums = {self.n1, self.n2, self.n3, self.n4, self.n5, self.n6}
        win_nums = {
            round_obj.win_n1,
            round_obj.win_n2,
            round_obj.win_n3,
            round_obj.win_n4,
            round_obj.win_n5,
            round_obj.win_n6,
        }

        matched = len(ticket_nums & win_nums)
        bonus_match = round_obj.bonus in ticket_nums

        rank = None
        if matched == 6:
            rank = 1
        elif matched == 5 and bonus_match:
            rank = 2
        elif matched == 5:
            rank = 3
        elif matched == 4:
            rank = 4
        elif matched == 3:
            rank = 5

        self.matched_count = matched
        self.is_bonus_matched = bonus_match
        self.rank = rank
        self.save()