from django.shortcuts import render,HttpResponse
from .models import *
from django.core.files.storage import FileSystemStorage
from datetime import datetime

# Create your views here.
def index(request):
    return render(request,"public/index.html")

def registration(request):
    if 'submit' in request.POST:
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        email=request.POST['email']
        dob=request.POST['dob']
        gender=request.POST['gender']
        # state=request.POST['state']
        # district=request.POST['district']
        # place=request.POST['place']
        # pincode=request.POST['pincode']
        # post=request.POST['post']
        phno=request.POST['phno']
        image=request.FILES['image']
        username=request.POST['username']
        password=request.POST['password'] 
        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs = FileSystemStorage()
        fp = fs.save(date, image)
        image_url=f"/static/media/{fp}"

        q1=Login(username=username,password=password,usertype='pending')
        q1.save()
        q2=Author(firstname=firstname,lastname=lastname,dob=dob,gender=gender,image=image_url,phno=phno,email=email,LOGIN_id=q1.pk,status='pending')
        q2.save()
        return HttpResponse(""" <script> alert('added succesfully');window.location='/login'</script> """)
    return render(request,"public/registration.html")


def login(request):
    if 'submit' in request.POST:
        username=request.POST['username']
        password=request.POST['password']
        
        if Login.objects.filter(username=username,password=password).exists():
            obj=Login.objects.get(username=username,password=password)
            request.session['login_id']=obj.pk
            
            if obj.usertype=='admin':
                request.session['log']="in"
                return HttpResponse(f"<script>alert('Admin login success');window.location='/admin_home'</script>")

            if obj.usertype=='author':
                request.session['log']="in"
                q = Author.objects.get(LOGIN_id=request.session['login_id'])
                if q:
                    request.session['author_id']=q.pk
                return HttpResponse(f"<script>alert('Author login success');window.location='/author_home'</script>")
            
            if obj.usertype=='visitor':
                 request.session['log']="in"
                 q = Visitor.objects.get(LOGIN_id=request.session['login_id'])
                 if q:
                     request.session['visitor_id']=q.pk
                 return HttpResponse(f"<script>alert('Visitor login success');window.location='/visitor_home'</script>")
        else:
             return HttpResponse(f"<script>alert('invalid..');window.location='login'</script>")
    return render(request,"public/login.html")


def adminview_category(request):
    data=Category.objects.all()
    return render(request,"admin/adminview_category.html",{'data':data})

def adminview_content(request):
    data=Content.objects.all()
    return render(request,"admin/adminview_content.html",{'data':data})

def delete_content(request,id):
    data=Content.objects.get(id=id)
    data.delete()
    return HttpResponse(f"<script>alert('Deleted successfully :) ');window.location='/adminview_content'</script>")

    
def delete_category(request,id):
    data=Category.objects.get(id=id)
    data.delete()
    return HttpResponse(f"<script>alert('Deleted successfully :) ');window.location='/adminview_category'</script>")


def admin_home(request):
    return render(request,"admin/admin_home.html")

def verify_author(request):
    data=Author.objects.all()
    return render(request,"admin/verify_author.html",{'data':data})

def verified_author(request):
    data=Author.objects.all()
    return render(request,"admin/verified_author.html",{'data':data})


def approve_author(request,id):
    q=Login.objects.get(id=id)
    q.usertype='author'
    q.save()
    q1=Author.objects.get(LOGIN_id=id)
    q1.status='Approved'
    q1.save()
    return HttpResponse("""<script>alert('approve success');window.location='/verified_author'</script>""")

def reject_author(request,id):
    q=Login.objects.get(id=id)
    q.usertype='Rejected'
    q1=Author.objects.get(LOGIN_id=id)
    q1.status='Rejected'
    q1.save()
    return HttpResponse("""<script>alert('reject success');window.location='/verify_author'</script>""")
      

def adminview_comments(request):
   data=Comment.objects.all()
   return render(request,"admin/adminview_comments.html",{'data':data})

def authoradd_category(request):
 if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You haven't logged in yet...!);window.location='/login'</script>")
 if 'submit' in request.POST:
        category=request.POST['category']
        q2=Category(category=category,AUTHOR_id=request.session['author_id'])
        q2.save()
        return HttpResponse(""" <script> alert('added succesfully');window.location='/author_home'</script> """)
 return render(request,"author/authoradd_category.html")

def author_home(request):
    return render(request,"author/author_home.html")

def authorview_category(request):
    data=Category.objects.all()
    return render(request,"author/authorview_category.html",{'data':data})

def authorview_content(request):
    data=Content.objects.all()
    return render(request,"author/authorview_content.html",{'data':data})

def delete_content(request,id):
    data=Content.objects.get(id=id)
    data.delete()
    return HttpResponse(f"<script>alert('Deleted successfully :) ');window.location='/authorview_content'</script>")

def delete_category(request,id):
    data=Category.objects.get(id=id)
    data.delete()
    return HttpResponse(f"<script>alert('Deleted successfully :) ');window.location='/authorview_category'</script>")

def authoradd_content(request):
    data = Category.objects.all()
    if 'submit' in request.POST:
        author_id=request.session['login_id']
        content=request.POST['content']
        title=request.POST['title']
        category=request.POST['category']
        published_date=request.POST['published_date']
        seo_title=request.POST['seo_title']
        description=request.POST['description']
        photo=request.FILES['photo']
        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs = FileSystemStorage()
        fp = fs.save(date, photo)
        image_url=f"/static/media/{fp}"
        q2=Content(CATEGORY_id=category,content=content,title=title,published_date=published_date,seo_title=seo_title,description=description,photo=image_url,AUTHOR_id=author_id)
        q2.save()
        return HttpResponse(""" <script> alert('added succesfully');window.location='/author_home'</script> """)
    return render(request,"author/authoradd_content.html", {"data": data})


def update_content(request,id):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You haven't logged in yet...!);window.location='/login'</script>")
    data=Author.objects.get(id=request.session['author_id'])
    if 'update' in request.POST:
        data.firstname=request.POST['content']
        data.image=request.FILES['image']
    
    return render(request,"author/update_content.html")

def authorview_comments(request):
    data=Comment.objects.all()
    return render(request,"author/authorview_comments.html",{'data':data})

from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, HttpResponse
from .models import Comment, Content  # Ensure you import your models
import datetime

def visitoradd_comments(request, id):
    content = Content.objects.get(id=id)  # Fetch the content object
    
    if 'submit' in request.POST:
        comment = request.POST['comment']  # Get the comment text
        
        # Save the comment to the database
        q2 = Comment(
            comment=comment, 
            date=datetime.datetime.now(), 
            CONTENT=content,  # Use the content object instead of ID
            VISITOR_id=request.session['visitor_id']
        )
        q2.save()

        return HttpResponse(""" <script> alert('Added successfully'); window.location='/visitor_home' </script> """)
    
    return render(request, "visitor/visitoradd_comments.html", {"content": content})

 

def visitorview_category(request):
    data=Category.objects.all()
    return render(request,"visitor/visitorview_category.html",{'data':data})

def visitorview_content(request):
    data=Content.objects.all()
    return render(request,"visitor/visitorview_content.html",{'data':data})

def visitorview_comments(request):
    data=Comment.objects.all()
    return render(request,"visitor/visitorview_comments.html",{'data':data})

def visitor_home(request):
    return render(request,"visitor/visitor_home.html")


def visitor_registration(request):

     if 'submit' in request.POST:
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        email=request.POST['email']
        dob=request.POST['dob']
        gender=request.POST['gender']
        # state=request.POST['state']
        # district=request.POST['district']
        # place=request.POST['place']
        # pincode=request.POST['pincode']
        # post=request.POST['post']
        phno=request.POST['phno']
        image=request.FILES['image']
        username=request.POST['username']
        password=request.POST['password'] 
        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs = FileSystemStorage()
        fp = fs.save(date, image)
        q1=Login(username=username,password=password,usertype='visitor')
        q1.save()
        q2=Visitor(firstname=firstname,lastname=lastname,dob=dob,gender=gender,image=fs.url(fp),phno=phno,email=email,LOGIN_id=q1.pk)
        q2.save()
        return HttpResponse(""" <script> alert('added succesfully');window.location='/login'</script> """)
     return render(request,"public/visitor_registration.html")


def author_editprofile(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You haven't logged in yet...!);window.location='/login'</script>")
    data=Author.objects.get(id=request.session['author_id'])
    if 'update' in request.POST:
        data.firstname=request.POST['firstname']
        data.lastname=request.POST['lastname']
        data.email=request.POST['email']
        data.dob=request.POST['dob']
        data.gender=request.POST['gender']
        data.state=request.POST['state']
        data.district=request.POST['district']
        data.place=request.POST['place']
        data.pincode=request.POST['pincode']
        data.post=request.POST['post']
        data.phno=request.POST['phno']
        data.image=request.FILES['image']
    return render(request,"author/author_editprofile.html", {'data': data})



def visitor_editprofile(request):
    if request.session['log']=="out":
        return HttpResponse(f"<script>alert('You haven't logged in yet...!);window.location='/login'</script>")
    data=Visitor.objects.get(id=request.session['visitor_id'])
    if 'update' in request.POST:
        data.firstname=request.POST['firstname']
        data.lastname=request.POST['lastname']
        data.email=request.POST['email']
        data.dob=request.POST['dob']
        data.gender=request.POST['gender']
        data.state=request.POST['state']
        data.district=request.POST['district']
        data.place=request.POST['place']
        data.pincode=request.POST['pincode']
        data.post=request.POST['post']
        data.phno=request.POST['phno']
        data.image=request.FILES['image']
    return render(request,"visitor/visitor_editprofile.html", {'data': data})


def author_changepassword(request):
    if request.session['log']=="out":
        return HttpResponse("<script>alert('You haven't logged in yet...!');window.location='/login'</script>")
    login_id=request.session['login_id']
    chpd=Login.objects.get(id=login_id)
    if 'submit' in request.POST:
        password=request.POST['password']
        confirm_password=request.POST['confirm_password']
        if password==confirm_password:
            chpd.password=password
            chpd.save()
            return HttpResponse("<script>alert('your password have been changed');window.location='/author_home'</script>")
        else:
            return HttpResponse("<script>alert('your entered password is wrong');window.location='/author_changepassword'</script>")
    return render(request,'author/author_changepassword.html')


def visitor_changepassword(request):
    if request.session['log']=="out":
        return HttpResponse("<script>alert('You haven't logged in yet...!');window.location='/login'</script>")
    login_id=request.session['login_id']
    chpd=Login.objects.get(id=login_id)
    if 'submit' in request.POST:
        password=request.POST['password']
        confirm_password=request.POST['confirm_password']
        if password==confirm_password:
            chpd.password=password
            chpd.save()
            return HttpResponse("<script>alert('your password have been changed');window.location='/visitor_home'</script>")
        else:
            return HttpResponse("<script>alert('your entered password is wrong');window.location='/visitor_changepassword'</script>")
    return render(request,'visitor/visitor_changepassword.html')



# Specific topic realted ChatBot


import google.generativeai as genai
import json
from django.http import JsonResponse
from django.shortcuts import render

# Google Gemini API Key (Ensure you store it securely in environment variables)
GOOGLE_API_KEY = 'AIzaSyAgRd8Ki4jyBgMxgRmIhZhtGfonrKHuaKM'

# Configure Gemini AI
genai.configure(api_key=GOOGLE_API_KEY)

# Select Gemini Model
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_gemini_response(user_message):
    """
    Generates AI responses using the Google Gemini API.
    """
    try:
        # Contextual prompt to improve response accuracy
        # context_prompt = (
        #     "You are an AI chatbot specialized in discussing blogs, content writing, and "
        #     "blogging strategies. Please provide detailed, informative, and relevant answers. \n\n"
        #     f"User: {user_message}"
        # )
        context_prompt=user_message

        response = model.generate_content(context_prompt)
        return response.text if response else "I'm unable to process your request right now."

    except Exception as e:
        print(f"Error generating response: {e}")
        return "Sorry, I encountered an error while generating a response."

def chatbot(request):
    """
    Renders the chatbot UI.
    """
    return render(request, "visitor/chatbot.html")

def chat(request):
    """
    Handles user messages via API and returns AI-generated responses.
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '').strip()

            # Validate if the message is related to blogs or content writing
            # blog_keywords = ['blog', 'content', 'writing', 'SEO', 'marketing', 'strategy', 'articles']
            # if not any(keyword in user_message.lower() for keyword in blog_keywords):
            #     return JsonResponse({'response': 'Please ask questions related to blogging, content writing, or SEO.'})

            # Generate response using Gemini AI
            gemini_response = generate_gemini_response(user_message)

            return JsonResponse({'response': gemini_response})

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            print(f"Unexpected error: {e}")
            return JsonResponse({'error': 'Something went wrong. Please try again later.'}, status=500)

    return JsonResponse({'error': 'Invalid request method'}, status=405)
