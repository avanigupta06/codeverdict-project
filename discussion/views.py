from django.shortcuts import render, redirect, get_object_or_404
from .models import DiscussionPost, DiscussionComment
from django.contrib.auth.decorators import login_required
from home.models import Problem
from django.conf import settings

def discussion_list(request):
    posts = DiscussionPost.objects.all().order_by('-created_at')
    return render(request, 'list.html', {'posts': posts})


def discussion_detail(request, post_id):
    post = get_object_or_404(DiscussionPost, id=post_id)
    comments = post.comments.filter(parent=None)
    return render(request, 'detail.html', {
        'post': post,
        'comments': comments
    })


@login_required(login_url='login')
def create_post(request):
    problems = Problem.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        problem_id = request.POST.get('problem')

        problem = None
        if problem_id:
            problem = Problem.objects.get(id=problem_id)

        post = DiscussionPost.objects.create(
            user=request.user,
            title=title,
            content=content,
            problem=problem
        )

        return redirect('discussion_detail', post.id)  # 🔥 better UX

    return render(request, 'create.html', {'problems': problems})


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(DiscussionPost, id=post_id)

    if request.method == 'POST':
        content = request.POST['content']

        DiscussionComment.objects.create(
            post=post,
            user=request.user,
            content=content
        )

    return redirect('discussion_detail', post_id=post_id)