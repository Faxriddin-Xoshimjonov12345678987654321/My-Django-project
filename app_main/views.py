from django.shortcuts import render

from app_main.models import Post



def post_page(request):
    posts = Post.objects.all()

    return render(
        request=request,
        template_name="post_page.html",
        context={"posts": posts}
    )
