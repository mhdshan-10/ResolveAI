from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import TicketForm
from .models import Ticket
from accounts.models import User
from django.core.exceptions import PermissionDenied
from ai_assistant.services import ask_ai


@login_required
def all_tickets(request):

    if request.user.role != 'admin':
        raise PermissionDenied

    tickets = Ticket.objects.all().order_by('-created_at')

    return render(request, 'dashboard/all_tickets.html', {
        'tickets': tickets
    })


@login_required
def home(request):

    if request.user.role == 'admin':

        total_tickets = Ticket.objects.count()

        open_tickets = Ticket.objects.filter(
            status='open'
        ).count()

        resolved_tickets = Ticket.objects.filter(
            status='resolved'
        ).count()

        total_users = User.objects.count()

        agents = User.objects.filter(role='agent')

        agent_performance = []

        for agent in agents:
            assigned_count = Ticket.objects.filter(
                assigned_to=agent
            ).count()

            resolved_count = Ticket.objects.filter(
                assigned_to=agent,
                status='resolved'
            ).count()

            agent_performance.append({
                'name': agent.get_full_name() or agent.username,
                'assigned_count': assigned_count,
                'resolved_count': resolved_count,
            })

        
        status_labels = [
            label for value, label in Ticket.STATUS_CHOICES
        ]

        status_values = [
            Ticket.objects.filter(status=value).count()
            for value, label in Ticket.STATUS_CHOICES
        ]

        
        category_labels = [
            label for value, label in Ticket.CATEGORY_CHOICES
        ]

        category_values = [
            Ticket.objects.filter(category=value).count()
            for value, label in Ticket.CATEGORY_CHOICES
        ]

        return render(request, 'dashboard/admin_dashboard.html', {
            'total_tickets': total_tickets,
            'open_tickets': open_tickets,
            'resolved_tickets': resolved_tickets,
            'total_users': total_users,
            'status_labels': status_labels,
            'status_values': status_values,
            'category_labels': category_labels,
            'category_values': category_values,
            'agent_performance' : agent_performance,
        })

    elif request.user.role == 'agent':

        tickets = Ticket.objects.all().order_by('-created_at')

        return render(request, 'dashboard/agent_dashboard.html', {
            'tickets': tickets
        })

    else:

        tickets = Ticket.objects.filter(
            created_by=request.user
        ).order_by('-created_at')

        total_tickets = tickets.count()
        open_tickets = tickets.filter(status='open').count()
        progress_tickets = tickets.filter(status='in_progress').count()
        resolved_tickets = tickets.filter(status='resolved').count()

        return render(request, 'dashboard/user_dashboard.html', {
            'tickets': tickets[:5],
            'total_tickets': total_tickets,
            'open_tickets': open_tickets,
            'progress_tickets': progress_tickets,
            'resolved_tickets': resolved_tickets,
        })


@login_required
def create_ticket(request):

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()

            prompt = f"""
                Analyze this support ticket.

                Title: {ticket.title}
                Description: {ticket.description}

                Return the result in exactly this format:

                Category: technical/billing/general/other
                Priority: low/medium/high
                Summary: A short summary of the issue.
                Suggested Solution: Simple steps to solve the issue.

                Choose only one category and one priority.
                Keep the response simple and clear.
            """

            analysis = ask_ai(prompt)

            for line in analysis.splitlines():
                if line.lower().startswith('category:'):
                    category = line.split(':', 1)[1].strip().lower()

                    if category in dict(Ticket.CATEGORY_CHOICES):
                        ticket.category = category

            ticket.ai_analysis = analysis
            ticket.save()

            return redirect('solution_portal', ticket_id=ticket.id)

    else:
        form = TicketForm()

    return render(request, 'dashboard/create_ticket.html', {
        'form': form
    })


@login_required
def my_tickets(request):

    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(request, 'dashboard/my_tickets.html', {
        'tickets': tickets
    })


@login_required
def assign_ticket(request, ticket_id):

    if request.user.role != 'admin':
        raise PermissionDenied

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        agent_id = request.POST.get('agent')

        agent = get_object_or_404(
            User,
            id=agent_id,
            role='agent'
        )

        ticket.assigned_to = agent
        ticket.save()

        return redirect('all_tickets')

    agents = User.objects.filter(role='agent')

    return render(request, 'dashboard/assign_ticket.html', {
        'ticket': ticket,
        'agents': agents
    })


@login_required
def update_ticket_status(request, ticket_id):

    if request.user.role != 'agent':
        raise PermissionDenied

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        new_status = request.POST.get('status')

        if new_status in dict(Ticket.STATUS_CHOICES):
            ticket.status = new_status
            ticket.save()

    return redirect('home')


@login_required
def ticket_details(request, ticket_id):

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.user.role == 'user' and ticket.created_by != request.user:
        raise PermissionDenied

    return render(request, 'dashboard/ticket_details.html', {
        'ticket': ticket
    })


@login_required
def users_list(request):

    if request.user.role != 'admin':
        raise PermissionDenied

    users = User.objects.all().order_by('username')

    return render(request, 'dashboard/users.html', {
        'users': users
    })


@login_required
def agents_list(request):

    if request.user.role != 'admin':
        raise PermissionDenied

    agents = User.objects.filter(
        role='agent'
    ).order_by('username')

    return render(request, 'dashboard/agents.html', {
        'agents': agents
    })


@login_required
def analytics(request):

    if request.user.role != 'admin':
        raise PermissionDenied

    tickets = Ticket.objects.all()

    context = {
        'total_tickets': tickets.count(),
        'open_tickets': tickets.filter(status='open').count(),
        'progress_tickets': tickets.filter(status='in_progress').count(),
        'resolved_tickets': tickets.filter(status='resolved').count(),
        'total_users': User.objects.filter(role='user').count(),
        'total_agents': User.objects.filter(role='agent').count(),
        'assigned_tickets': tickets.filter(assigned_to__isnull=False).count(),
    }

    return render(request, 'dashboard/analytics.html', context)


@login_required
def settings_page(request):

    if request.user.role != 'admin':
        raise PermissionDenied

    return render(request, 'dashboard/settings.html')


@login_required
def solution_portal(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        created_by=request.user
    )

    return render(request, 'dashboard/soltnportal.html', {
        'ticket': ticket
    })