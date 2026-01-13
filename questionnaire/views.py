from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import LFEQuestionnaire
from .forms import LFEQuestionnaireForm
from .utils import generate_pdf
from datetime import datetime


def home(request):
    """Homepage view"""
    return render(request, 'questionnaire/home.html')


def questionnaire_form(request):
    """View for the questionnaire form"""
    if request.method == 'POST':
        form = LFEQuestionnaireForm(request.POST)
        if form.is_valid():
            questionnaire = form.save()
            
            # Auto-generate and download PDF
            pdf_buffer = generate_pdf(questionnaire)
            response = HttpResponse(pdf_buffer, content_type='application/pdf')
            filename = f'LFE_Questionnaire_{questionnaire.respondent_name.replace(" ", "_")}_{datetime.now().strftime("%Y%m%d")}.pdf'
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            
            # Store success message in session
            messages.success(request, f'Questionnaire submitted successfully! PDF downloaded: {filename}')
            
            return response
        else:
            messages.error(request, 'Please fill all required fields.')
    else:
        form = LFEQuestionnaireForm()
    
    return render(request, 'questionnaire/form.html', {'form': form})


def success(request, pk):
    """Success page after form submission"""
    questionnaire = get_object_or_404(LFEQuestionnaire, pk=pk)
    return render(request, 'questionnaire/success.html', {'questionnaire': questionnaire})


def download_pdf(request, pk):
    """Generate and download PDF of the questionnaire"""
    questionnaire = get_object_or_404(LFEQuestionnaire, pk=pk)
    
    # Generate PDF
    pdf_buffer = generate_pdf(questionnaire)
    
    # Create response
    response = HttpResponse(pdf_buffer, content_type='application/pdf')
    filename = f'LFE_Questionnaire_{questionnaire.respondent_name.replace(" ", "_")}_{datetime.now().strftime("%Y%m%d")}.pdf'
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    return response


def view_submissions(request):
    """View all submissions"""
    submissions = LFEQuestionnaire.objects.all()
    return render(request, 'questionnaire/submissions.html', {'submissions': submissions})
