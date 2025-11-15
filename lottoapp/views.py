from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
import random

from .models import LottoRound, LottoTicket
from .forms import LottoPurchaseForm

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout

from django.db.models import Count
from django.contrib.admin.views.decorators import staff_member_required


def round_list(request):
    rounds = LottoRound.objects.all().order_by('-round_no')
    return render(request, 'lottoapp/round_list.html', {'rounds': rounds})


@login_required
def buy_ticket(request, round_no):
    lotto_round = get_object_or_404(LottoRound, round_no=round_no)

    if request.method == 'POST':
        form = LottoPurchaseForm(request.POST)
        if form.is_valid():
            purchase_type = form.cleaned_data['purchase_type']

            if purchase_type == 'AUTO':
                numbers = random.sample(range(1, 46), 6)
            else:
                numbers = [
                    form.cleaned_data[f'n{i}'] for i in range(1, 7)
                ]

            ticket = LottoTicket.objects.create(
                user=request.user,
                lotto_round=lotto_round,
                purchase_type=purchase_type,
                n1=numbers[0],
                n2=numbers[1],
                n3=numbers[2],
                n4=numbers[3],
                n5=numbers[4],
                n6=numbers[5],
            )

            return render(
                request,
                'lottoapp/buy_success.html',
                {'ticket': ticket}
            )
    else:
        form = LottoPurchaseForm()

    return render(
        request,
        'lottoapp/buy_ticket.html',
        {
            'round': lotto_round,
            'form': form,
        }
    )

@login_required
def my_tickets(request):
    tickets = (
        LottoTicket.objects
        .select_related('lotto_round')
        .filter(user=request.user)
        .order_by('-lotto_round__round_no', '-created_at')
    )

    return render(
        request,
        'lottoapp/my_ticket.html',
        {'tickets': tickets}
    )

@login_required
def dashboard(request):
    return render(request, 'lottoapp/dashboard.html', {})

def logout_view(request):
    auth_logout(request)
    return redirect('login')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('lottoapp:dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'lottoapp/sign_up.html', {'form': form})

@staff_member_required
def round_stats(request):
    rounds = LottoRound.objects.all().order_by('-round_no')

    stats_list = []

    for r in rounds:
        tickets_qs = LottoTicket.objects.filter(lotto_round=r)

        total_tickets = tickets_qs.count()
        total_sales = total_tickets * 5000

        winners_by_rank = (
            tickets_qs
            .exclude(rank__isnull=True)
            .values('rank')
            .order_by('rank')
            .annotate(count=Count('id'))
        )

        rank_counts = {item['rank']: item['count'] for item in winners_by_rank}

        stats_list.append({
            'round': r,
            'total_tickets': total_tickets,
            'total_sales': total_sales,
            'rank_counts': rank_counts,
        })

    return render(request, 'lottoapp/round_stats.html', {
        'stats_list': stats_list,
    })
