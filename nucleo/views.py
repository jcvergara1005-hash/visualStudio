from django.shortcuts import render

def index(request):

    context = {
        "link_infografia": "https://i.postimg.cc/3R9nXMXF/infografia.png",
        "link_guia_pdf": "drive.google.com/file/d/1Yx8Kd6Xob3JIZyAXFNkG69zmh6tW1v3x/preview?usp=sharing",
        "link_presentacion_slides": "https://docs.google.com/presentation/d/1FtV1rtmXTkWVsMjclEFOYddj7vLf3vxj/preview#slide=id.p1",
        "link_video_tutorial": "https://youtu.be/Racu9NUZR0o?si=R3ULqaXCOZnKZH6o",
    }

    return render(request, 'index.html', context)