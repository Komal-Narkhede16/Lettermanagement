from django.shortcuts import render
from letter.models import incoming
from letter.models import outgoing
from datetime import datetime
from django.contrib.auth.decorators import login_required


  # Import the model


def incomingletters(request):
    if request.method == "POST":

     dateL = request.POST.get('dateL')
     particular = request.POST.get('particular')
     address = request.POST.get('address')
     action = request.POST.get('action')
     remark = request.POST.get('remark')
     data = incoming(dateL = dateL,particular = particular,address = address,action = action,remark = remark)
     data.save()
    return render(request, 'incomingletter.html')

def outgoing_view(request):
    if request.method == "POST":
        dateO = request.POST.get('dateO')
        particularO = request.POST.get('particularO')
        sender = request.POST.get('sender')
        location = request.POST.get('location')
        remarkO = request.POST.get('remarkO')
        new_outgoing = outgoing(dateO=dateO, particularO=particularO, sender=sender, location=location, remarkO=remarkO)
        new_outgoing.save()
        return render(request, 'outgoiningletter.html')
    return render(request, 'outgoiningletter.html')  # Return the form again on GET request

# 

# views.py
def incoming_letters(request):
    incoming_data = incoming.objects.all()  
    
   

        

    return render(request, 'search.html', {'incoming_data': incoming_data})


def outgoining_letters(request):
    outgoing_data = outgoing.objects.all() 
    return render(request, 'searchO.html', {'outgoing_data': outgoing_data})



from django.shortcuts import render, redirect
from .models import Student, StudentCourse
from .forms import StudentCourseForm

def add_student_course(request):
    if request.method == "POST":
        student_name = request.POST.get('student_name')  # Get the student name from the form
        student_course = request.POST.get('student_course')  # Get the student course

        # Create or get the student
        student, created = Student.objects.get_or_create(student_name=student_name)

        # Create a new course for the student
        StudentCourse.objects.create(student=student, student_course=student_course)

         # Redirect to a success page or another view

    form = StudentCourseForm()
    return render(request, 'Student_informstion.html', {'form': form})


"""from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from .models import CustomUser

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from .models import CustomUser

def register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Optional: You can add basic validation here
        if username and password:
            # Hash the password before saving
            hashed_password = make_password(password)
            
            # Save the user to the database with the hashed password
            CustomUser.objects.create(username=username, password=hashed_password)
            return redirect('home')  # redirect after successful registration
        else:
            return render(request, 'signup.html', {'error': 'Please fill out all fields.'})

    return render(request, 'signup.html')
"""


from django.shortcuts import render, redirect



# your_app/views.py

def set_new_password(request):
    return render(request,'set_password.html')






# views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import incoming
from .forms import IncomingLetterForm

def edit_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        form = IncomingLetterForm(request.POST, instance=letter)
        if form.is_valid():
            form.save()
            return redirect('search')  # Redirect back to table view
    else:
        form = IncomingLetterForm(instance=letter)
    return render(request, 'edit_letter.html', {'form': form})

def delete_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        letter.delete()
        return redirect('search')  # Redirect after deletion
    return render(request, 'confirm_delete.html', {'letter': letter})

from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from .models import incoming  # Replace with your actual model name

@require_POST
def delete_all_letters(request):
    incoming.objects.all().delete()
    return redirect('search')  # Replace 'search' with your target page name





from django.shortcuts import render, get_object_or_404, redirect
from .models import outgoing
from .forms import OutgoingForm
from django.views.decorators.csrf import csrf_exempt

def edit_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        form = OutgoingForm(request.POST, instance=letter)
        if form.is_valid():
            form.save()
            return redirect('searchO')  # redirect to your list/search page
    else:
        form = OutgoingForm(instance=letter)
    return render(request, 'edit_outgoing.html', {'form': form})

@csrf_exempt
def delete_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        letter.delete()
        return redirect('searchO')
    return render(request, 'delete_outgoing.html', {'letter': letter})

from django.shortcuts import redirect
from .models import outgoing
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def delete_all_outgoing(request):
    if request.method == 'POST':
        outgoing.objects.all().delete()
        return redirect('searchO')  # Or wherever you want to redirect


import requests
from django.conf import settings

def register_view(request):
    if request.method == 'POST':
        recaptcha_response = request.POST.get('g-recaptcha-response')
        data = {
            'secret': 'YOUR_SECRET_KEY_HERE',
            'response': recaptcha_response
        }
        r = requests.post('https://www.google.com/recaptcha/api/siteverify', data=data)
        result = r.json()

        if result['success']:
            # proceed with registration
            ...
        else:
            messages.error(request, 'Invalid reCAPTCHA. Please try again.')

    return render(request, 'signup.html')




from django.shortcuts import render
from .models import CustomUser

from django.contrib.auth.hashers import check_password
from django.shortcuts import render
from .models import CustomUser
from django.contrib import messages

def delete_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # Fetch the user by username
            user = CustomUser.objects.get(username=username)

            # Check if the password matches using check_password
            if user.check_password(password):
                if user.is_active:
                    user.is_active = False  # Deactivate the user
                    user.save()
                    messages.success(request, "Your account has been deactivated.")
                else:
                    messages.warning(request, "Account is already deactivated.")
            else:
                messages.error(request, "Incorrect password.")

        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid username. User not found.")

    return render(request, 'delete_user.html')


from django.contrib.auth.hashers import check_password
from django.shortcuts import render
from django.contrib import messages
from .models import CustomUser

def reactivate_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # Fetch the user by username
            user = CustomUser.objects.get(username=username)

            # Check if the password matches using check_password
            if check_password(password, user.password):  # Use check_password to verify hashed password
                if user.is_active:
                    messages.info(request, "Account is already active.")
                else:
                    user.is_active = True
                    user.save()
                    messages.success(request, "Your account has been reactivated successfully!")
            else:
                messages.error(request, "Incorrect password.")

        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid username. User not found.")

    return render(request, 'reactivate_user.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import CustomUser

def permanently_delete_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = CustomUser.objects.get(username=username)

            # ✅ Use check_password to compare the plain password with the hashed one
            if user.check_password(password):
                user.delete()  # 💣 PERMANENT DELETE
                messages.success(request, "Your account has been permanently deleted.")
                return redirect('register')  # redirect after deletion
            else:
                messages.error(request, "Incorrect password.")

        except CustomUser.DoesNotExist:
            messages.error(request, "User not found.")

    return render(request, 'permanent_delete.html')




"""from django.shortcuts import render
from .models import CustomUser  # import your custom model

def delete_user(request):
    message = ""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = CustomUser.objects.get(username=username, password=password)
            user.delete()
            message = "User deleted securely."
        except CustomUser.DoesNotExist:
            message = "Invalid credentials. User not found."

    return render(request, 'delete_user.html', {'message': message})"""





"""import csv
from django.http import HttpResponse
from .models import DeletedIncoming

def download_deleted_data_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="deleted_letters_backup.csv"'

    writer = csv.writer(response)
    writer.writerow(['Original ID', 'Date', 'Particular', 'Address', 'Action', 'Remark', 'Deleted At'])

    for item in DeletedIncoming.objects.all():
        writer.writerow([
            item.original_id,
            item.dateL,
            item.particular,
            item.address,
            item.action,
            item.remark,
            item.deleted_at
        ])

    return response"""




from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CustomUser
from .forms import UsernameForm, ResetPasswordForm
from django.contrib.auth.hashers import make_password

def check_username(request):
    """View to check if the username exists for resetting the password."""
    if request.method == 'POST':
        form = UsernameForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            try:
                user = CustomUser.objects.get(username=username)
                request.session['reset_username'] = user.username  # Store username in session
                return redirect('reset_password')  # Redirect to the reset password page
            except CustomUser.DoesNotExist:
                messages.error(request, "User does not exist.")
    else:
        form = UsernameForm()

    return render(request, 'check_username.html', {'form': form})


def reset_password(request):
    """View to reset the password after username verification."""
    username = request.session.get('reset_username')
    if not username:
        return redirect('check_username')  # Redirect if no username is found in session

    try:
        user = CustomUser.objects.get(username=username)
    except CustomUser.DoesNotExist:
        messages.error(request, "Session expired or user not found.")
        return redirect('check_username')  # Redirect if user not found

    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_pass = form.cleaned_data['new_password']
            confirm_pass = form.cleaned_data['confirm_password']

            if new_pass != confirm_pass:
                messages.error(request, "Passwords do not match.")
            elif len(new_pass) < 8:
                messages.error(request, "Password must be at least 8 characters long.")
            else:
                user.set_password(new_pass)  # Hash the new password
                user.save()  # Save the user with the new password
                messages.success(request, "Password reset successful.")
                del request.session['reset_username']  # Clear the session data
                return redirect('login')  # Redirect to login page after success
    else:
        form = ResetPasswordForm()

    return render(request, 'reset_password.html', {'form': form})


"""from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CustomUser

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = CustomUser.objects.get(username=username)

            # 🔐 Check if user is active
            if not user.is_active:
                messages.error(request, "Your account has been deactivated.")
                return render(request, 'login.html')

            # ✅ Now check password using Django's check_password() method
            if user.check_password(password):  # Use check_password to verify the password
                messages.success(request, "You have successfully logged in!")
                return redirect('home')
            else:
                messages.error(request, "Invalid password.")

        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')"""




 




# views.py

from .utils import archive_letter  
 

def edit_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        form = OutgoingForm(request.POST, instance=letter)
        if form.is_valid():
            archive_letter(letter, 'edited')  # <-- Archive before saving edit
            form.save()
            return redirect('searchO')
    else:
        form = OutgoingForm(instance=letter)
    return render(request, 'edit_outgoing.html', {'form': form})

@csrf_exempt
def delete_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        archive_letter(letter, 'deleted')  # <-- Archive before delete
        letter.delete()
        return redirect('searchO')
    return render(request, 'delete_outgoing.html', {'letter': letter})


@csrf_exempt
def delete_all_outgoing(request):
    if request.method == 'POST':
        for letter in outgoing.objects.all():
            archive_letter(letter, 'deleted')  # Archive each before delete
        outgoing.objects.all().delete()
        return redirect('searchO')


from .models import incoming, IncomingHistory

def edit_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        form = IncomingLetterForm(request.POST, instance=letter)
        if form.is_valid():
            # Store old data in history before saving
            IncomingHistory.objects.create(
                original_id=letter.id,
                dateL=letter.dateL,
                particular=letter.particular,
                address=letter.address,
                action=letter.action,
                remark=letter.remark,
                change_type='EDIT'
            )
            form.save()
            return redirect('search')
    else:
        form = IncomingLetterForm(instance=letter)
    return render(request, 'edit_letter.html', {'form': form})




def delete_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        # Store data before deletion
        IncomingHistory.objects.create(
            original_id=letter.id,
            dateL=letter.dateL,
            particular=letter.particular,
            address=letter.address,
            action=letter.action,
            remark=letter.remark,
            change_type='DELETE'
        )
        letter.delete()
        return redirect('search')
    return render(request, 'confirm_delete.html', {'letter': letter})



@require_POST
def delete_all_letters(request):
    letters = incoming.objects.all()
    for letter in letters:
        IncomingHistory.objects.create(
            original_id=letter.id,
            dateL=letter.dateL,
            particular=letter.particular,
            address=letter.address,
            action=letter.action,
            remark=letter.remark,
            change_type='DELETE'
        )
    letters.delete()
    return redirect('search')


import openpyxl
from django.http import HttpResponse
from .models import IncomingHistory

def export_history_to_excel(request):
    # Excel workbook आणि sheet तयार करा
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Incoming History"

    # Header row
    ws.append(['Original ID', 'Date', 'Particular', 'Address', 'Action', 'Remark', 'Changed At', 'Change Type'])

    # Data rows
    for record in IncomingHistory.objects.all():
        ws.append([
            record.original_id,
            record.dateL.strftime('%Y-%m-%d'),
            record.particular,
            record.address,
            record.action,
            record.remark,
            record.changed_at.strftime('%Y-%m-%d %H:%M:%S'),
            record.change_type
        ])

    # Response तयार करा
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = 'attachment; filename=IncomingHistory.xlsx'
    wb.save(response)
    return response


import openpyxl
from django.http import HttpResponse
from .models import ArchivedOutgoing

def export_outgoing_history_to_excel(request):
    # Excel workbook आणि sheet तयार करा
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Outgoing History"

    # Header row
    ws.append([
        'Original ID', 'Date', 'Particular', 'Sender',
        'Location', 'Remark', 'Action Type', 'Action Date'
    ])

    # Data rows
    for record in ArchivedOutgoing.objects.all():
        ws.append([
            record.original_id,
            record.dateO.strftime('%Y-%m-%d'),
            record.particularO,
            record.sender,
            record.location,
            record.remarkO,
            record.action_type,
            record.action_date.strftime('%Y-%m-%d %H:%M:%S')
        ])

    # Response तयार करा
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = 'attachment; filename=ArchivedOutgoing.xlsx'
    wb.save(response)
    return response


from django.shortcuts import render
from django.http import HttpResponse
from .forms import AdminForm
from .models import User


def admin_view(request):
    if request.method == 'POST':
        form = AdminForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            try:
                user = User.objects.get(username=username, password=password)
                
                # ✅ Store user ID in session
                request.session['user_id'] = user.id

                # Redirect to home page
                return redirect('HomeAdmin')
            except User.DoesNotExist:
                return HttpResponse("Invalid username or password.")
    else:
        form = AdminForm()

    return render(request, 'admin.html', {'form': form})




from .models import User

def HomeAdmin(request):
    user_id = request.session.get('user_id')
    if user_id:
        try:
            user = User.objects.get(id=user_id)
            return render(request, 'HomeAdmin.html', {'username': user.username})
        except User.DoesNotExist:
            pass
    return render(request, 'HomeAdmin.html', {'username': 'Guest'})

def logout_view(request):
    request.session.flush()
    return redirect('admin') 

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from .models import CustomUser

def register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            hashed_password = make_password(password)
            user = CustomUser.objects.create(username=username, password=hashed_password)

            # ✅ Store username in session after signup
            request.session['username'] = user.username

            return redirect('home')  # Go to home page
        else:
            return render(request, 'signup.html', {'error': 'Please fill out all fields.'})

    return render(request, 'signup.html')


from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = CustomUser.objects.get(username=username)

            if not user.is_active:
                messages.error(request, "Your account has been deactivated.")
                return render(request, 'login.html')

            if user.check_password(password):
                request.session['username'] = user.username  # ✅ Store username
                messages.success(request, "You have successfully logged in!")
                return redirect('home')
            else:
                messages.error(request, "Invalid password.")
        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')


def home(request):
    username = request.session.get('username')  # Get current user from session
    return render(request, 'home.html', {'username': username})

def logout_views(request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect('login')


from django.shortcuts import render, redirect, get_object_or_404
from .models import incoming, IncomingHistory
from .forms import IncomingLetterForm

def edit_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        form = IncomingLetterForm(request.POST, instance=letter)
        if form.is_valid():
            # Store old data in history before saving
            username = request.session.get('username')  # Get the username from session

            IncomingHistory.objects.create(
                original_id=letter.id,
                dateL=letter.dateL,
                particular=letter.particular,
                address=letter.address,
                action=letter.action,
                remark=letter.remark,
                change_type='EDIT',
                username=username  # Save the username of the user making the edit
            )
            form.save()
            return redirect('search')  # Redirect to some view after saving
    else:
        form = IncomingLetterForm(instance=letter)
    return render(request, 'edit_letter.html', {'form': form})


def delete_letter(request, id):
    letter = get_object_or_404(incoming, id=id)
    if request.method == 'POST':
        # Store data before deletion
        username = request.session.get('username')  # Get the username from session

        IncomingHistory.objects.create(
            original_id=letter.id,
            dateL=letter.dateL,
            particular=letter.particular,
            address=letter.address,
            action=letter.action,
            remark=letter.remark,
            change_type='DELETE',
            username=username  # Save the username of the user making the delete
        )
        letter.delete()  # Delete the letter
        return redirect('search')  # Redirect to some view after deletion
    return render(request, 'confirm_delete.html', {'letter': letter})


@require_POST
def delete_all_letters(request):
    letters = incoming.objects.all()
    username = request.session.get('username')  # Get the username from session
    
    for letter in letters:
        IncomingHistory.objects.create(
            original_id=letter.id,
            dateL=letter.dateL,
            particular=letter.particular,
            address=letter.address,
            action=letter.action,
            remark=letter.remark,
            change_type='DELETE',
            username=username  # Save the username of the user making the delete
        )
    
    letters.delete()  # Delete all letters
    return redirect('search')  # Redirect to some view after deletion


def edit_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        form = OutgoingForm(request.POST, instance=letter)
        if form.is_valid():
            archive_letter(letter, 'edited', request)  # ✅ Pass request
            form.save()
            return redirect('searchO')
    else:
        form = OutgoingForm(instance=letter)
    return render(request, 'edit_outgoing.html', {'form': form})


@csrf_exempt
def delete_letterO(request, pk):
    letter = get_object_or_404(outgoing, pk=pk)
    if request.method == 'POST':
        archive_letter(letter, 'deleted', request)  # ✅ Pass request
        letter.delete()
        return redirect('searchO')
    return render(request, 'delete_outgoing.html', {'letter': letter})


@csrf_exempt
def delete_all_outgoing(request):
    if request.method == 'POST':
        for letter in outgoing.objects.all():
            archive_letter(letter, 'deleted', request)  # ✅ Pass request
        outgoing.objects.all().delete()
        return redirect('searchO')
