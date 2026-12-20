from django.shortcuts import render, get_object_or_404
from .services import ask_ai
from django.contrib.auth.decorators import login_required
from .models import Conversation, Message



def analyze_ticket(request):

    result = None

    if request.method == 'POST':

        issue = request.POST.get('issue')

        prompt = f"""
        Analyze this support issue:

        {issue}

        Provide:
        1. Category
        2. Priority (Low, Medium, High)
        3. Short Summary
        4. Suggested Solution

        Keep the answer simple and clear.
        """

        result = ask_ai(prompt)

    return render(request, 'ai_assistant/analyze.html', {
        'result': result
    })


@login_required(login_url='/accounts/login/')
def support_chat(request):

    conversation_id = request.GET.get('conversation_id') or request.POST.get('conversation_id')

    if conversation_id:
        conversation = get_object_or_404(
            Conversation,
            id=conversation_id,
            user=request.user
        )
    else:
        conversation = None

    if request.method == 'POST':

        if conversation is None :
            conversation = Conversation.objects.create(
                user=request.user
            )

        message = request.POST.get('message', '').strip()

        if message:
            Message.objects.create(
                conversation=conversation,
                role='user',
                content=message
            )

            history = conversation.messages.all().order_by('-created_at')[1:13]
            history = reversed(history)

            prompt = """
                    You are Resolve AI, a professional technical support assistant.

                    Your responsibilities:
                    1. Understand the user's technical problem.
                    2. Provide simple, accurate troubleshooting steps.
                    3. Give instructions one step at a time when appropriate.
                    4. Remember previous messages in the conversation.
                    5. Never repeat steps the user has already tried.
                    6. If a step fails, suggest the next suitable solution.
                    7. Ask a relevant question if more information is needed.

                    Response formatting:
                    - Use clear, simple English.
                    - Use numbered steps for troubleshooting.
                    - Keep paragraphs short.
                    - Avoid unnecessary explanations.
                    - Do not use Markdown symbols such as ** or ##.
                    - Do not repeat generic greetings in every reply.
                    - Respond naturally to casual messages.

                    Always focus on solving the user's actual problem.
                    """

            for old_message in history:
                prompt += f"\n{old_message.role}: {old_message.content}"

            prompt += f"\nuser: {message}\nassistant:"

            reply = ask_ai(prompt)

            Message.objects.create(
                conversation=conversation,
                role='assistant',
                content=reply
            )

            if conversation.title == "New Conversation":
                conversation.title = message[:50]
                conversation.save()

    messages = conversation.messages.all() if conversation else []

    conversations = Conversation.objects.filter(
        user=request.user
    ).order_by('-updated_at')

    return render(request, 'ai_assistant/chat.html', {
        'conversation': conversation,
        'messages': messages,
        'conversations': conversations
    })