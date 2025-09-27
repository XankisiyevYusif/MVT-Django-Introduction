from django.http import HttpResponse, HttpResponseNotFound, HttpResponseBadRequest
from django.shortcuts import render, redirect, get_object_or_404
# from . import data
from django.urls import reverse
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Post
from .forms import PostForm

from django.db.models import Q

def post_list(request):
    q=(request.GET.get('q') or "").strip()
    qs=Post.objects.all()
    if q:
        qs=qs.filter(
            Q(title__icontains=q) | Q(content__icontains=q)
        ).distinct()

    paginator = Paginator(qs, 5)
    page_number = request.GET.get('page') or 1
    page_obj=paginator.get_page(page_number)

    return render(request, 'blog/post_list.html', {
        'page_obj':page_obj,
        'posts':page_obj.object_list,
        "q":q
        })

def post_search(request):
    return post_list(request)

def post_create(request):
    if request.method == "GET":
        form = PostForm()
        return render(request, 'blog/post_form.html', {'form': form, "mode": "create"})

    form = PostForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Post created successfully")
        return redirect('blog:post_list')

    messages.error(request, "There were errors in Form")
    return render(request, 'blog/post_form.html', {'form': form, "mode": "create"})
    if request.method == "GET":
        form=PostForm()

        return render(request, 'blog/post_form.html', {'form':form,"mode":"create"})

    form=PostForm(request.POST)
    if form.is_valid():
        post=form.save()

        messages.success(request, "Post created successfully")
        return redirect('blog:post_detail',slug=post.slug)

    messages.error(request, "There were errors in Form")
    return render(request, 'blog/post_form.html', {'form':form,"mode":"create"})

def post_detail_by_pk(request, pk:int):
    post=get_object_or_404(Post,pk=pk) #ORM SELECT WHERE id=pk
    return render(request, 'blog/post_detail.html', {'post':post})

def post_detail_by_slug(request, slug:str):
    post=get_object_or_404(Post,slug=slug) #ORM SELECT WHERE slug=slug . . .
    return render(request, 'blog/post_detail.html', {'post':post})

def post_edit(request, pk:int):
    post=get_object_or_404(Post,pk=pk)
    if request.method == "GET":
        form=PostForm(instance=post)
        return render(request, 'blog/post_form.html', {'form':form,"mode":"edit","post":post})
    form=PostForm(request.POST, instance=post)
    if form.is_valid():
        post=form.save() # ORM updated
        messages.success(request, "Post edited successfully")
        return redirect('blog:post_detail',slug=post.slug)

    messages.error(request, "There were errors in Form")
    return render(request, 'blog/post_form.html', {'form':form,"mode":"edit","post":post})

def post_delete(request, pk:int):
    post=get_object_or_404(Post,pk=pk)
    if request.method == "GET":
        return render(request, 'blog/post_confirm_delete.html', {'post':post})
    post.delete()
    messages.success(request, "Post deleted successfully")
    return redirect('blog:post_list')

